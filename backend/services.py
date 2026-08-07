from pypdf import PdfReader
from io import BytesIO


def extract_pdf_text(file_bytes: bytes, max_chars: int = 20000) -> str:
    reader = PdfReader(BytesIO(file_bytes))
    chunks = []
    total = 0
    for page in reader.pages:
        txt = page.extract_text() or ""
        if not txt:
            continue
        remaining = max_chars - total
        if remaining <= 0:
            break
        chunks.append(txt[:remaining])
        total += len(chunks[-1])
    return "\n".join(chunks).strip()


def generate_mock_certification(text: str, doc_type: str) -> str:
    doc_label = {
        "requirements": "Requirements Specification",
        "verification": "Verification & Validation Plan",
        "traceability": "Compliance Matrix / Traceability",
        "test": "Test Procedure",
        "safety": "Safety Assessment Summary",
    }.get(doc_type, "Certification Summary")

    header = (
        f"Document: {doc_label}\n"
        "Document ID: CERT-ONB-001\n"
        "Revision: 0.1\n"
        "Prepared by: Compliance Lead\n"
        "Date: 2026-02-15\n\n"
    )

    if doc_type == "requirements":
        body = (
            "1. Introduction\n"
            "1.1 Purpose and Scope\n"
            "Define onboarding requirements and baseline compliance expectations.\n\n"
            "2. Applicable and Reference Documents\n"
            "- EASA Part 21 (organizational compliance)\n"
            "- ECSS-Q-ST-20 (quality assurance)\n"
            "- ISO 9001 (QMS baseline)\n\n"
            "3. System Description\n"
            "Overview of onboarding intake, document control, and requirements baselining.\n\n"
            "4. Requirements (with IDs)\n"
            "REQ-001: System shall accept project submissions with complete metadata.\n"
            "REQ-002: System shall version and retain onboarding documents for 10 years.\n"
            "REQ-003: System shall map scope to applicable standards.\n"
            "REQ-004: System shall generate a baseline requirements list within 48 hours.\n\n"
            "5. Assumptions & Constraints\n"
            "- Inputs are searchable PDF.\n"
            "- Access restricted to authorized users.\n\n"
            "6. Acceptance Criteria\n"
            "- Each requirement is verifiable by Review, Test, Analysis, or Inspection.\n\n"
            "7. Sign-off\n"
            "Prepared by: ______________________  Date: __________\n"
            "Reviewed by: ______________________  Date: __________\n"
            "Approved by: ______________________  Date: __________\n"
        )
    elif doc_type == "verification":
        body = (
            "1. Introduction\n"
            "1.1 Purpose and Scope\n"
            "Define verification and validation approach for onboarding requirements.\n\n"
            "2. Applicable and Reference Documents\n"
            "- Requirements specification\n"
            "- Applicable standards\n\n"
            "3. System Description\n"
            "Summary of the onboarding system and interfaces.\n\n"
            "4. Verification and Validation Process\n"
            "4.1 Verification Methods\n"
            "R = Review, T = Test, A = Analysis, I = Inspection\n"
            "4.2 Validation Methods\n"
            "- Stakeholder review and operational demonstration\n\n"
            "5. Verification and Validation Implementation\n"
            "- Verify each shall-requirement with an explicit method.\n"
            "- Maintain verification matrix for traceability.\n\n"
            "6. Verification Matrix (excerpt)\n"
            "REQ-001 | Method: R,T | Procedure: TEST-001\n"
            "REQ-002 | Method: R,I | Procedure: TEST-002\n"
            "REQ-003 | Method: A,R | Procedure: TEST-003\n"
            "REQ-004 | Method: T   | Procedure: TEST-004\n\n"
            "7. System Certification Products\n"
            "- Verification matrix and results\n"
            "- Test reports and review records\n\n"
            "8. Sign-off\n"
            "Prepared by: ______________________  Date: __________\n"
            "Reviewed by: ______________________  Date: __________\n"
            "Approved by: ______________________  Date: __________\n"
        )
    elif doc_type == "traceability":
        body = (
            "1. Purpose\n"
            "Provide end-to-end traceability from requirements to evidence and tests.\n\n"
            "2. Requirements Verification Matrix\n"
            "REQ-001 | Design: SPEC-1.1 | Method: R,T | Evidence: EVID-001 | Test: TEST-001\n"
            "REQ-002 | Design: SPEC-1.2 | Method: R,I | Evidence: EVID-002 | Test: TEST-002\n"
            "REQ-003 | Design: SPEC-1.3 | Method: A,R | Evidence: EVID-003 | Test: TEST-003\n"
            "REQ-004 | Design: SPEC-1.4 | Method: T   | Evidence: EVID-004 | Test: TEST-004\n\n"
            "3. Evidence Register\n"
            "EVID-001: Submission metadata form\n"
            "EVID-002: Versioning log\n"
            "EVID-003: Standards mapping report\n"
            "EVID-004: Requirements baseline export\n\n"
            "4. Open Gaps\n"
            "- REQ-005 pending evidence assignment.\n\n"
            "5. Sign-off\n"
            "Prepared by: ______________________  Date: __________\n"
            "Reviewed by: ______________________  Date: __________\n"
            "Approved by: ______________________  Date: __________\n"
        )
    elif doc_type == "test":
        body = (
            "1. Test Objective\n"
            "Verify onboarding submission intake and requirements baseline generation.\n\n"
            "2. Test Setup\n"
            "- Environment: Staging\n"
            "- Input: Sample onboarding package (PDF)\n\n"
            "3. Procedure\n"
            "STEP-1: Upload onboarding package.\n"
            "STEP-2: Validate metadata completeness.\n"
            "STEP-3: Generate baseline requirements.\n\n"
            "4. Pass/Fail Criteria\n"
            "- Pass if baseline generated within 48 hours and audit trail recorded.\n\n"
            "5. Results\n"
            "- Status: Pending execution\n\n"
            "6. Sign-off\n"
            "Executed by: ______________________  Date: __________\n"
            "Reviewed by: ______________________  Date: __________\n"
        )
    elif doc_type == "safety":
        body = (
            "1. Scope\n"
            "Safety assessment summary for onboarding workflow risks.\n\n"
            "2. Hazards (excerpt)\n"
            "HZ-001: Incomplete metadata leads to incorrect requirements baseline.\n"
            "HZ-002: Unauthorized access to onboarding documents.\n\n"
            "3. Severity & Likelihood (qualitative)\n"
            "HZ-001: Major / Occasional\n"
            "HZ-002: Hazardous / Remote\n\n"
            "4. Mitigations\n"
            "HZ-001: Mandatory metadata validation gate.\n"
            "HZ-002: Role-based access controls and audit logging.\n\n"
            "5. Residual Risk\n"
            "All hazards acceptable with mitigations in place.\n\n"
            "6. Sign-off\n"
            "Prepared by: ______________________  Date: __________\n"
            "Reviewed by: ______________________  Date: __________\n"
            "Approved by: ______________________  Date: __________\n"
        )
    else:
        body = (
            "1. Scope\n"
            "Certification summary placeholder.\n\n"
            "2. Sign-off\n"
            "Prepared by: ______________________  Date: __________\n"
        )

    return header + body
