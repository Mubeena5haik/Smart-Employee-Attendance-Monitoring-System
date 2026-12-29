"""Main Streamlit entry point and role-based router for Smart Employee Attendance & Monitoring System."""

from __future__ import annotations

import streamlit as st

import config
from authentication.login import current_user, is_authenticated, logout_user, render_login_page
from database.connection import get_db_dialect, init_db
from pages import (
    admin_dashboard,
    analytics,
    attendance_history,
    attendance_monitoring,
    employee_dashboard,
    employee_registration,
    reports,
)
from utils.ui_theme import apply_custom_theme

st.set_page_config(
    page_title=config.APP_TITLE,
    page_icon=config.APP_ICON,
    layout="wide",
    initial_sidebar_state="expanded",
)


@st.cache_resource
def _bootstrap_database() -> bool:
    init_db()
    return True


def main() -> None:
    apply_custom_theme()
    _bootstrap_database()

    if not is_authenticated():
        render_login_page()
        return

    user = current_user() or {}
    role = user.get("role", "employee")

    if role == "admin":
        nav_pages = {
            "Admin Dashboard": admin_dashboard.render,
            "Face Recognition Kiosk": attendance_monitoring.render,
            "Employees & Face Reg": employee_registration.render,
            "Attendance History": attendance_history.render,
            "Analytics": analytics.render,
            "Reports & Exports": reports.render,
        }
        default_page = "Admin Dashboard"
    else:
        nav_pages = {
            "Employee Dashboard": employee_dashboard.render,
            "Attendance History": attendance_history.render,
            "Reports & Exports": reports.render,
        }
        default_page = "Employee Dashboard"

    page_names = list(nav_pages.keys())
    if st.session_state.get("active_page") not in page_names:
        st.session_state["active_page"] = default_page

    with st.sidebar:
        st.markdown(
            f"""
            <div style="padding: 0.4rem 0 0.8rem 0;">
                <div style="font-size: 1.4rem; font-weight: 700; color: #FFFFFF;">
                    {config.APP_ICON} SmartAttend AI
                </div>
                <div style="font-size: 0.78rem; color: #94A3B8;">
                    {config.ORGANIZATION_NAME}
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.markdown(
            f"""
            <div style="background: rgba(255,255,255,0.08); border-radius: 10px; padding: 0.7rem 0.85rem; margin-bottom: 1rem;">
                <div style="font-weight: 600; font-size: 0.92rem; color: #FFFFFF;">{user.get('name', 'User')}</div>
                <div style="font-size: 0.76rem; color: #CBD5E1; text-transform: uppercase; letter-spacing: 0.04em;">
                    {role} • {user.get('department', '')}
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        selected_page = st.radio(
            "Navigation",
            page_names,
            index=page_names.index(st.session_state["active_page"]),
            label_visibility="collapsed",
        )
        st.session_state["active_page"] = selected_page

        st.markdown("---")
        st.caption(f"DB: {get_db_dialect()}")
        st.caption(f"TZ: {config.TIMEZONE_NAME}")
        if st.button("🚪 Sign Out", use_container_width=True):
            logout_user()

    # Render selected module
    nav_pages[selected_page]()


if __name__ == "__main__":
    main()
