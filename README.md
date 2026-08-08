<h1 align="center">AI Certification Site HTMX</h1>

<p align="center">
  A compact document-certification workflow prototype built with Python, FastHTML, HTMX, and Tailwind CSS.
</p>

<p align="center">
  <img alt="Python" src="https://img.shields.io/badge/Python-FastHTML-3776AB?logo=python&logoColor=white">
  <img alt="HTMX" src="https://img.shields.io/badge/HTMX-interactions-3366CC?logo=htmx&logoColor=white">
  <img alt="Tailwind CSS" src="https://img.shields.io/badge/Tailwind%20CSS-UI-06B6D4?logo=tailwindcss&logoColor=white">
  <img alt="Status" src="https://img.shields.io/badge/status-prototype-F59E0B">
</p>

## Overview

AI Certification Site HTMX explores a lightweight workflow for turning uploaded technical PDFs into structured certification-style summaries. It combines server-rendered Python views with targeted HTMX updates, keeping the interface responsive without a large client-side framework.

The prototype supports company metadata, document upload and validation, certification history, and downloadable summary output.

## Product Preview

<table>
  <tr>
    <td align="center" width="100%">
      <img src="assets/screenshots/01-workspace-overview.png" width="900" alt="AI Certification Site workspace overview"><br>
      <strong>Workspace overview</strong><br>
      <sub>Manage company, programme, and contact information.</sub>
    </td>
  </tr>
  <tr>
    <td align="center" width="100%">
      <img src="assets/screenshots/02-certification-workflow.png" width="900" alt="AI Certification Site document upload workflow"><br>
      <strong>Certification workflow</strong><br>
      <sub>Upload technical PDFs and select the required document type.</sub>
    </td>
  </tr>
  <tr>
    <td align="center" width="100%">
      <img src="assets/screenshots/03-certification-history.png" width="900" alt="AI Certification Site saved certification outputs"><br>
      <strong>Certification history</strong><br>
      <sub>Review, manage, and download generated certification outputs.</sub>
    </td>
  </tr>
</table>

<p align="center"><sub>All screenshots contain fictional demonstration data.</sub></p>

## Core Workflow

1. Sign in to the workspace.
2. Maintain company and certification-program information.
3. Upload a PDF and choose its document type.
4. Extract text and generate a structured certification summary.
5. Review saved certifications.
6. Download results as text or PDF.

## Supported Document Types

- Requirements Specification
- Verification & Validation Plan
- Compliance Matrix / Traceability
- Test Procedure
- Safety Assessment Summary

## Highlights

- Server-rendered FastHTML interface
- Partial-page HTMX form submissions and updates
- PDF text extraction with pypdf
- Certification-style summary generation
- Local JSON persistence for fictional prototype data
- Certification history with deletion controls
- Text and PDF export
- Responsive Tailwind CSS and DaisyUI interface
- Environment-configured, session-protected workspace routes

## Technology

| Area | Technology |
| --- | --- |
| Application | Python, FastHTML, Uvicorn |
| Interactions | HTMX |
| Styling | Tailwind CSS, DaisyUI, PostCSS |
| Documents | pypdf, ReportLab |
| Prototype storage | JSON files |

## Project Structure

~~~text
.
├── backend/       # Application setup, routes, services, and storage
├── frontend/      # Layouts, pages, and reusable components
├── static/        # Generated CSS, source styles, and favicon
├── data/          # Fictional local prototype data
├── main.py        # ASGI application entry point
└── requirements.txt
~~~

## Local Development

### 1. Install Python dependencies

~~~bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
~~~

### 2. Install and build the CSS

~~~bash
npm install
npm run build:css
~~~

### 3. Configure authentication

Copy `.env.example` to `.env`, replace every placeholder, and export `APP_USERNAME`, `APP_PASSWORD`, and `SESSION_SECRET` in your shell or deployment platform. The `.env` file is ignored by Git.

### 4. Start the application

~~~bash
uvicorn main:app --reload
~~~

Then open `http://127.0.0.1:8000`.

## Try the Demo Workflow

A fictional, extraction-friendly verification plan is included at
`examples/aeroguard_vvp_test_document.pdf`.

1. Sign in to the local workspace.
2. Open the document upload workflow.
3. Select **Verification & Validation Plan** as the document type.
4. Upload the sample PDF and generate its certification summary.
5. Compare the result with the extraction checklist on the final page.

The sample deliberately contains passed, failed, conditional, planned, and
incomplete evidence. It should produce a **not ready for certification**
assessment and must not be treated as a real engineering or compliance record.

## Prototype Notice

This repository is a product prototype, not a production certification authority. Generated summaries must be reviewed by a qualified person before any compliance or certification decision.

Before production deployment, use production-grade persistence, validate uploaded files rigorously, and add role-based authorization, audit logging, testing, and operational safeguards.

## Privacy

This public repository contains fictional demonstration records only. Uploaded technical documents may contain confidential information; do not use sensitive documents unless the environment, storage, retention, and access controls have been reviewed and approved.

## Ownership

This project is shared publicly for portfolio review. All source code, product concepts, and related assets remain reserved by their respective owner unless explicitly stated otherwise.

Copyright © 2026 Spyridon Charitakis. All rights reserved. No permission is granted to copy, modify, distribute, or use this project or its assets without prior written authorization.
