from fasthtml.common import *
from .components import nav_link, user_box


def build_sidebar(active, user, show_cert_dot):
    nav_links = Div(
        nav_link("Overview", "/overview", active == "overview"),
        nav_link("Certify", "/certify", active == "certify"),
        nav_link(
            "My Certifications",
            "/certifications",
            active == "certifications",
            indicator=show_cert_dot and active != "certifications",
        ),
        cls="space-y-1",
    )

    return Div(
        Div(
            Div("Xcert pico AI", cls="text-xs tracking-[0.3em] text-slate-500"),
            cls="space-y-1",
        ),
        Div(nav_links, cls="mt-6"),
        user_box(user),
        cls="hidden lg:flex lg:flex-col lg:w-64 lg:h-screen lg:sticky lg:top-0 lg:py-8 lg:px-6 lg:bg-white/80 lg:border-r lg:border-slate-200",
        id="sidebar",
    )


def layout(hdrs, active, header_title, header_subtitle, content, user, header_actions=None, show_cert_dot=False):
    head = Head(
        Meta(charset="utf-8"),
        Meta(name="viewport", content="width=device-width, initial-scale=1"),
        Title("Xcert pico AI — Compliance Workspace"),
        *hdrs,
        Style(
            """
            :root{color-scheme:light;}
            html,body{font-family:'Manrope',ui-sans-serif,system-ui}
            :root{--rounded-box: 0.5rem; --rounded-btn: 0.5rem; --rounded-badge: 0.5rem;}
            .fade-in{animation: fadeInUp .5s ease-out both;}
            .elevate{transition: transform .18s ease, box-shadow .18s ease, border-color .18s ease;}
            .elevate:hover{transform: translateY(-2px); box-shadow: 0 8px 24px rgba(15,23,42,.08); border-color: rgba(37,99,235,.25);}
            .navlink{transition: background-color .18s ease, color .18s ease, border-color .18s ease;}
            .navlink:hover{background-color: rgba(37,99,235,.08); color: #0f172a;}
            .ghost-cta{transition: transform .18s ease, box-shadow .18s ease;}
            .ghost-cta:hover{transform: translateY(-1px); box-shadow: 0 6px 18px rgba(15,23,42,.08);}
            .subtle-underline{background: linear-gradient(90deg, rgba(37,99,235,.2), rgba(14,165,233,.2)); background-size: 0% 2px; background-repeat: no-repeat; background-position: 0 100%; transition: background-size .2s ease;}
            .subtle-underline:hover{background-size: 100% 2px;}
            @keyframes fadeInUp{from{opacity:0; transform: translateY(6px);} to{opacity:1; transform: translateY(0);}}
            """
        ),
    )

    sidebar = build_sidebar(active, user, show_cert_dot)

    header = Div(
        Div(
            header_title,
            cls="text-2xl md:text-3xl font-semibold text-slate-900",
        ),
        P(
            header_subtitle,
            cls="text-slate-600 text-sm md:text-base",
        ),
        cls="space-y-1",
    )

    actions = header_actions or ""

    main = Div(
        Div(header, actions, cls="flex items-start justify-between gap-4"),
        Div(
            Div(content, cls="fade-in"),
            cls="mt-8",
        ),
        cls="flex-1 p-6 md:p-10",
    )

    body = Body(
        Div(
            Div(sidebar, main, cls="flex items-start"),
        ),
        cls="min-h-screen bg-gradient-to-b from-sky-50 via-slate-100 to-slate-200 text-slate-900",
    )

    return Html(head, body, data_theme="corporate")
