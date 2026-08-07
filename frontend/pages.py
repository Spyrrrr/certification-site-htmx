from fasthtml.common import *
from .layout import layout
from .components import cert_delete_button


def login_page(hdrs, error=None):
    return Html(
        Head(
            Meta(charset="utf-8"),
            Meta(name="viewport", content="width=device-width, initial-scale=1"),
            Title("Xcert pico AI — Login"),
            *hdrs,
        ),
        Body(
            Div(
                Div(
                    H1("Xcert pico AI", cls="text-3xl font-semibold text-slate-900"),
                    P("Sign in to your workspace.", cls="text-slate-600"),
                    cls="space-y-2 text-center",
                ),
                Form(
                    Div(
                        Input(
                            name="username",
                            placeholder="Username",
                            cls="input input-bordered w-full",
                            style="width:18rem",
                            value="",
                            autocomplete="off",
                            required=True,
                        ),
                        cls="w-72 mx-auto",
                    ),
                    Div(
                        Input(
                            name="password",
                            placeholder="Password",
                            type="password",
                            cls="input input-bordered w-full",
                            style="width:18rem",
                            value="",
                            autocomplete="off",
                            required=True,
                        ),
                        cls="w-72 mx-auto",
                    ),
                    Button("Sign in", cls="btn btn-primary mx-auto block", style="width:18rem"),
                    cls="mt-6 flex flex-col items-center gap-4",
                    method="post",
                    action="/login",
                    autocomplete="off",
                ),
                Div(
                    P(error, cls="text-error text-sm"),
                    cls="mt-3",
                )
                if error
                else "",
                cls="card bg-white border border-slate-200 shadow-sm p-6 w-full max-w-sm mx-auto",
            ),
            cls="min-h-screen bg-gradient-to-b from-sky-50 via-slate-100 to-slate-200 flex items-center justify-center px-6 text-slate-900",
        ),
        data_theme="corporate",
    )


def page_overview(hdrs, user, company, edit, show_cert_dot=False):
    company = company or {}

    def _v(key):
        return company.get(key, "")

    summary = Div(
        Div(
            Div("Company", cls="text-xs text-slate-500"),
            Div(_v("company_name") or "—", cls="text-sm font-semibold text-slate-900"),
            cls="space-y-1",
        ),
        Div(
            Div("Program", cls="text-xs text-slate-500"),
            Div(_v("program_name") or "—", cls="text-sm font-medium text-slate-800"),
            cls="space-y-1",
        ),
        Div(
            Div("Industry", cls="text-xs text-slate-500"),
            Div(_v("industry") or "—", cls="text-sm font-medium text-slate-800"),
            cls="space-y-1",
        ),
        Div(
            Div("Region", cls="text-xs text-slate-500"),
            Div(_v("region") or "—", cls="text-sm font-medium text-slate-800"),
            cls="space-y-1",
        ),
        Div(
            Div("Contact", cls="text-xs text-slate-500"),
            Div(_v("contact_name") or "—", cls="text-sm font-medium text-slate-800"),
            cls="space-y-1",
        ),
        Div(
            Div("Email", cls="text-xs text-slate-500"),
            Div(_v("contact_email") or "—", cls="text-sm font-medium text-slate-800"),
            cls="space-y-1",
        ),
        cls="card bg-white border border-slate-200 shadow-sm p-6 md:p-8 elevate flex flex-row flex-wrap items-start justify-between gap-6",
    )

    form = Form(
        Div(
            Label("Company Name", cls="text-sm text-slate-600"),
            Input(name="company_name", value=_v("company_name"), cls="input input-bordered w-full"),
            cls="space-y-2",
        ),
        Div(
            Label("Program / Project", cls="text-sm text-slate-600"),
            Input(name="program_name", value=_v("program_name"), cls="input input-bordered w-full"),
            cls="space-y-2",
        ),
        Div(
            Label("Industry", cls="text-sm text-slate-600"),
            Input(name="industry", value=_v("industry"), cls="input input-bordered w-full"),
            cls="space-y-2",
        ),
        Div(
            Label("Primary Contact", cls="text-sm text-slate-600"),
            Input(name="contact_name", value=_v("contact_name"), cls="input input-bordered w-full"),
            cls="space-y-2",
        ),
        Div(
            Label("Contact Email", cls="text-sm text-slate-600"),
            Input(name="contact_email", type="email", value=_v("contact_email"), cls="input input-bordered w-full"),
            cls="space-y-2",
        ),
        Div(
            Label("Region / HQ", cls="text-sm text-slate-600"),
            Input(name="region", value=_v("region"), cls="input input-bordered w-full"),
            cls="space-y-2",
        ),
        cls="grid grid-cols-1 md:grid-cols-2 gap-4",
        method="post",
        action="/overview",
        id="overview-form",
    )

    edit_form = Div(
        form,
        cls="card bg-white border border-slate-200 shadow-sm p-5 md:p-6 elevate mt-4",
    )

    content = Div(
        edit_form if edit else Div(summary, cls="mt-2"),
    )

    if edit:
        actions = Div(
            Button("Save", cls="btn btn-primary btn-sm", type="submit", form="overview-form"),
            A("Cancel", href="/overview", cls="btn btn-ghost btn-sm"),
            cls="flex gap-2",
        )
    else:
        actions = Div(
            A("Edit", href="/overview?edit=1", cls="btn btn-outline btn-sm"),
            cls="flex gap-2",
        )

    return layout(
        hdrs,
        "overview",
        "Overview",
        "Company profile and program metadata.",
        content,
        user,
        header_actions=actions,
        show_cert_dot=show_cert_dot,
    )


def _cert_result(summary, filename, error):
    result = ""
    if error:
        result = Div(P(error, cls="text-error text-sm"))
    elif summary:
        result = Div(
            Div(
                Div(
                    "Certification generated successfully. You can view your newly created certification on the My Certifications page.",
                    cls="alert alert-success text-sm",
                    id="cert-success",
                ),
                Script("setTimeout(()=>{const el=document.getElementById('cert-success'); if(el){el.style.display='none';}}, 3000);"),
                cls="mb-4",
            ),
            Div(
                "",
                **{
                    "hx-get": "/sidebar/partial?active=certify",
                    "hx-trigger": "load",
                    "hx-target": "#sidebar",
                    "hx-swap": "outerHTML",
                },
            ),
            cls="mt-4",
        )
    return Div(result, id="cert-result")


def page_certify(hdrs, user, summary, filename, error, show_cert_dot=False):
    upload_form = Form(
        Div(
            Div(
                Label("Upload PDF", cls="text-sm text-slate-600"),
                Input(
                    name="file",
                    type="file",
                    accept="application/pdf",
                    cls="file-input file-input-primary w-full",
                    required=True,
                ),
                cls="space-y-2",
            ),
            Div(
                Label("Document Type", cls="text-sm text-slate-600"),
                Select(
                    Option("Requirements Specification", value="requirements"),
                    Option("Verification & Validation Plan", value="verification"),
                    Option("Compliance Matrix / Traceability", value="traceability"),
                    Option("Test Procedure", value="test"),
                    Option("Safety Assessment Summary", value="safety"),
                    name="doc_type",
                    cls="select select-bordered w-full",
                    required=True,
                ),
                cls="space-y-2",
            ),
            Div(
                Label(" ", cls="text-sm text-slate-600"),
                Button("Generate Certification Summary", cls="btn btn-primary w-full"),
                cls="space-y-2",
            ),
            cls="grid grid-cols-1 lg:grid-cols-3 gap-4 items-end",
        ),
        cls="space-y-2",
        method="post",
        action="/certify",
        enctype="multipart/form-data",
        **{
            "hx-post": "/certify/partial",
            "hx-target": "#cert-result",
            "hx-swap": "outerHTML",
            "hx-encoding": "multipart/form-data",
        },
    )

    content = Div(
        Div(
            upload_form,
            cls="card bg-white border border-slate-200 shadow-sm p-5 md:p-6 elevate mt-2",
        ),
        _cert_result(summary, filename, error),
    )

    return layout(
        hdrs,
        "certify",
        "Certify",
        "Upload a PDF to generate a certification-style summary.",
        content,
        user,
        show_cert_dot=show_cert_dot,
    )


def page_certifications(hdrs, user, certs, show_cert_dot=False):
    items = []
    for c in certs:
        doc_type = {
            "requirements": "Requirements Specification",
            "verification": "Verification & Validation Plan",
            "traceability": "Compliance Matrix / Traceability",
            "test": "Test Procedure",
            "safety": "Safety Assessment Summary",
        }.get(c.get("doc_type"), "Certification")
        items.append(
            Div(
                Div(
                    Span(doc_type, cls="badge badge-outline"),
                    cert_delete_button(c.get("id"), hx=True),
                    cls="flex items-center justify-between",
                ),
                Pre(c.get("summary", ""), cls="whitespace-pre-wrap text-sm text-slate-800 mt-3"),
                Div(
                    Div("Activity", cls="text-xs text-slate-500"),
                    Ul(
                        Li(f"Created: {c.get('created_at', '—')}", cls="text-xs text-slate-600"),
                        Li(f"Owner: {c.get('created_by', '—')}", cls="text-xs text-slate-600"),
                        Li(f"Source: {c.get('filename', '—')}", cls="text-xs text-slate-600"),
                        cls="mt-2 space-y-1",
                    ),
                    cls="mt-4",
                ),
                Div(
                    A("Download TXT", href=f"/certifications/{c.get('id')}/download?format=txt", cls="btn btn-xs btn-outline"),
                    A("Download PDF", href=f"/certifications/{c.get('id')}/download?format=pdf", cls="btn btn-xs btn-outline"),
                    cls="flex gap-2 mt-4",
                ),
                cls="card bg-white border border-slate-200 shadow-sm p-5 md:p-6 elevate",
                id=f"cert-card-{c.get('id')}",
            )
        )
    if not items:
        items = [Div("No certifications generated yet.", cls="text-slate-600 text-sm")]

    content = Div(
        Div(*items, cls="grid gap-4 md:grid-cols-2"),
    )

    return layout(
        hdrs,
        "certifications",
        "My Certifications",
        "Saved certification outputs.",
        content,
        user,
        show_cert_dot=show_cert_dot,
    )
