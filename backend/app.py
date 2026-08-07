from fasthtml.common import *
import os
import secrets

from .routes import register_routes

HDRS = (
    Script(src="https://unpkg.com/htmx.org@1.9.12"),
    Link(rel="stylesheet", href="/styles.css?v=2"),
    Link(rel="icon", href="/favicon.svg", type="image/svg+xml"),
    Link(
        href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700&display=swap",
        rel="stylesheet",
    ),
)

session_secret = os.getenv("SESSION_SECRET") or secrets.token_urlsafe(32)
app, rt = fast_app(pico=False, hdrs=HDRS, static_path="static", secret_key=session_secret)

register_routes(rt, HDRS)
