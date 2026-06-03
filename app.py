
import streamlit as st

st.set_page_config(
    page_title="TechAssist — IT Helpdesk",
    page_icon="🖥️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

from utils.auth import is_logged_in
from pages.login import show_login_page


if not is_logged_in():
    show_login_page()
else:
    from pages.home import show_home_page
    show_home_page()
