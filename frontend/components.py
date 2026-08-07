from fasthtml.common import *


def nav_link(label, href, active, indicator=False):
    base = "btn btn-sm btn-ghost justify-start w-full navlink"
    if active:
        base += " bg-primary/10 text-slate-900"
    dot = Span("", cls="inline-block w-2 h-2 rounded-full bg-emerald-500") if indicator else ""
    return A(
        Div(
            Span(label),
            dot,
            cls="flex items-center justify-between w-full",
        ),
        href=href,
        cls=base,
    )


def user_box(user):
    return Div(
        Div("Signed in as", cls="text-xs text-slate-500"),
        Div(user or "—", cls="text-sm font-medium text-slate-900"),
        Form(
            Button("Logout", cls="btn btn-xs btn-error mt-3 w-full"),
            method="post",
            action="/logout",
        ),
        cls="mt-auto card bg-white border border-slate-200 p-3 elevate",
    )


def cert_delete_button(cert_id: int, hx=False):
    attrs = {}
    if hx:
        attrs = {
            "hx-post": f"/certifications/{cert_id}/delete/partial",
            "hx-target": f"#cert-card-{cert_id}",
            "hx-swap": "outerHTML",
        }
    return Form(
        Button(
            "×",
            cls="btn btn-xs btn-error btn-circle text-lg leading-none",
            title="Delete",
            onclick="return confirm('Delete this certification?');",
        ),
        method="post",
        action=f"/certifications/{cert_id}/delete",
        **attrs,
    )
