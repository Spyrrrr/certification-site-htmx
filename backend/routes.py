from datetime import datetime
import hmac
import os
from starlette.datastructures import UploadFile
from starlette.responses import Response
from fasthtml.common import Redirect, Div

from frontend.pages import (
    login_page,
    page_overview,
    page_certify,
    page_certifications,
    _cert_result,
)
from frontend.layout import build_sidebar
from .storage import (
    load_notes,
    save_notes,
    load_company,
    save_company,
    load_certs,
    save_certs,
)
from .services import extract_pdf_text, generate_mock_certification


NOTES, NEXT_ID = load_notes()
COMPANY = load_company()
CERTIFICATIONS = load_certs()


def register_routes(rt, hdrs):
    def _require_user(session):
        if not session.get("user"):
            return Redirect("/login")
        return None

    @rt("/")
    def get(session):
        guard = _require_user(session)
        if guard:
            return guard
        return Redirect("/overview")

    @rt("/overview", methods=["GET"])
    def overview(session, edit: bool = False):
        guard = _require_user(session)
        if guard:
            return guard
        return page_overview(
            hdrs,
            session.get("user"),
            COMPANY,
            edit,
            show_cert_dot=bool(session.get("has_new_cert")),
        )

    @rt("/overview", methods=["POST"])
    def overview_post(
        session,
        company_name: str = "",
        program_name: str = "",
        industry: str = "",
        contact_name: str = "",
        contact_email: str = "",
        region: str = "",
    ):
        guard = _require_user(session)
        if guard:
            return guard
        global COMPANY
        COMPANY = {
            "company_name": (company_name or "").strip(),
            "program_name": (program_name or "").strip(),
            "industry": (industry or "").strip(),
            "contact_name": (contact_name or "").strip(),
            "contact_email": (contact_email or "").strip(),
            "region": (region or "").strip(),
        }
        save_company(COMPANY)
        return Redirect("/overview")

    @rt("/certify", methods=["GET"])
    def certify(session):
        guard = _require_user(session)
        if guard:
            return guard
        return page_certify(
            hdrs,
            session.get("user"),
            None,
            None,
            None,
            show_cert_dot=bool(session.get("has_new_cert")),
        )

    @rt("/certify", methods=["POST"])
    def certify_post(session, file: UploadFile, doc_type: str):
        guard = _require_user(session)
        if guard:
            return guard
        if not file or not file.filename:
            return page_certify(
                hdrs,
                session.get("user"),
                None,
                None,
                "Please upload a PDF.",
                show_cert_dot=bool(session.get("has_new_cert")),
            )
        if not file.filename.lower().endswith(".pdf"):
            return page_certify(
                hdrs,
                session.get("user"),
                None,
                None,
                "Only PDF files are supported.",
                show_cert_dot=bool(session.get("has_new_cert")),
            )
        file_bytes = file.file.read()
        text = extract_pdf_text(file_bytes)
        if not text:
            return page_certify(
                hdrs,
                session.get("user"),
                None,
                file.filename,
                "No extractable text found in this PDF.",
                show_cert_dot=bool(session.get("has_new_cert")),
            )
        summary = generate_mock_certification(text, doc_type)
        global CERTIFICATIONS
        record = {
            "id": int(datetime.now().timestamp()),
            "filename": file.filename,
            "doc_type": doc_type,
            "created_by": session.get("user") or "—",
            "summary": summary,
            "created_at": datetime.now().isoformat(timespec="seconds"),
        }
        CERTIFICATIONS = [record] + CERTIFICATIONS
        save_certs(CERTIFICATIONS)
        session["has_new_cert"] = True
        return page_certify(hdrs, session.get("user"), summary, file.filename, None, show_cert_dot=True)

    @rt("/certify/partial", methods=["POST"])
    def certify_post_partial(session, file: UploadFile, doc_type: str):
        guard = _require_user(session)
        if guard:
            return guard
        if not file or not file.filename:
            return _cert_result(None, None, "Please upload a PDF.")
        if not file.filename.lower().endswith(".pdf"):
            return _cert_result(None, None, "Only PDF files are supported.")
        file_bytes = file.file.read()
        text = extract_pdf_text(file_bytes)
        if not text:
            return _cert_result(None, file.filename, "No extractable text found in this PDF.")
        summary = generate_mock_certification(text, doc_type)
        global CERTIFICATIONS
        record = {
            "id": int(datetime.now().timestamp()),
            "filename": file.filename,
            "doc_type": doc_type,
            "created_by": session.get("user") or "—",
            "summary": summary,
            "created_at": datetime.now().isoformat(timespec="seconds"),
        }
        CERTIFICATIONS = [record] + CERTIFICATIONS
        save_certs(CERTIFICATIONS)
        session["has_new_cert"] = True
        return _cert_result(summary, file.filename, None)

    @rt("/certifications")
    def certifications(session):
        guard = _require_user(session)
        if guard:
            return guard
        session.pop("has_new_cert", None)
        return page_certifications(hdrs, session.get("user"), CERTIFICATIONS, show_cert_dot=False)

    @rt("/sidebar/partial")
    def sidebar_partial(session, active: str = "overview"):
        guard = _require_user(session)
        if guard:
            return guard
        return build_sidebar(active, session.get("user"), bool(session.get("has_new_cert")))

    @rt("/certifications/{cert_id:int}/delete", methods=["POST"])
    def delete_cert(session, cert_id: int):
        guard = _require_user(session)
        if guard:
            return guard
        global CERTIFICATIONS
        CERTIFICATIONS = [c for c in CERTIFICATIONS if c.get("id") != cert_id]
        save_certs(CERTIFICATIONS)
        return Redirect("/certifications")

    @rt("/certifications/{cert_id:int}/delete/partial", methods=["POST"])
    def delete_cert_partial(session, cert_id: int):
        guard = _require_user(session)
        if guard:
            return guard
        global CERTIFICATIONS
        CERTIFICATIONS = [c for c in CERTIFICATIONS if c.get("id") != cert_id]
        save_certs(CERTIFICATIONS)
        return Response("")

    @rt("/certifications/{cert_id:int}/download")
    def download_cert(session, cert_id: int, format: str = "txt"):
        guard = _require_user(session)
        if guard:
            return guard
        cert = next((c for c in CERTIFICATIONS if c.get("id") == cert_id), None)
        if not cert:
            return Response("Not found", status_code=404)
        content = cert.get("summary", "")
        filename = cert.get("filename", "certification")
        base = filename.rsplit(".", 1)[0]
        if format == "pdf":
            try:
                from reportlab.pdfgen import canvas
                from io import BytesIO
                buffer = BytesIO()
                c = canvas.Canvas(buffer)
                y = 800
                for line in content.splitlines():
                    c.drawString(40, y, line[:120])
                    y -= 14
                    if y < 40:
                        c.showPage()
                        y = 800
                c.save()
                pdf = buffer.getvalue()
                return Response(
                    pdf,
                    media_type="application/pdf",
                    headers={"Content-Disposition": f'attachment; filename="{base}.pdf"'},
                )
            except Exception:
                return Response("PDF export failed", status_code=500)
        return Response(
            content,
            media_type="text/plain; charset=utf-8",
            headers={"Content-Disposition": f'attachment; filename="{base}.txt"'},
        )

    @rt("/login", methods=["GET"])
    def login(session):
        if session.get("user"):
            return Redirect("/")
        return login_page(hdrs)

    @rt("/login", methods=["POST"])
    def login_post(session, username: str, password: str):
        cleaned_user = (username or "").strip()
        cleaned_pass = (password or "").strip()
        if not cleaned_user or not cleaned_pass:
            return login_page(hdrs, error="Username and password are required.")
        expected_user = os.getenv("APP_USERNAME")
        expected_pass = os.getenv("APP_PASSWORD")
        if not expected_user or not expected_pass:
            return login_page(hdrs, error="Login is not configured for this deployment.")
        if not hmac.compare_digest(cleaned_user, expected_user) or not hmac.compare_digest(cleaned_pass, expected_pass):
            return login_page(hdrs, error="Invalid credentials.")
        session["user"] = cleaned_user
        return Redirect("/")

    @rt("/logout", methods=["POST"])
    def logout(session):
        session.pop("user", None)
        session.pop("has_new_cert", None)
        return Redirect("/login")
