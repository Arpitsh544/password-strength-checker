"""
Password Strength Checker — Streamlit Web App
A browser-based UI for the password strength checker. Reuses the core
scoring logic from password_checker.py. Passwords are checked entirely
in-memory in the browser session and are never stored, logged, or sent
anywhere outside this app.

Author: Arpit Sharma
License: MIT

Run locally with:
    streamlit run app.py
"""

import streamlit as st

from password_checker import check_password_strength

st.set_page_config(page_title="Password Strength Checker", page_icon="🔐", layout="centered")

RATING_COLORS = {
    "Very Weak": "#e74c3c",
    "Weak": "#e67e22",
    "Moderate": "#f1c40f",
    "Strong": "#2ecc71",
    "Very Strong": "#27ae60",
}

st.title("🔐 Password Strength Checker")
st.caption("Your password is checked locally in this session and is never stored, logged, or sent anywhere.")

password = st.text_input("Enter a password to check", type="password", placeholder="Type a password...")

if password:
    result = check_password_strength(password)
    rating = result["rating"]
    score = result["score"]
    max_score = result["max_score"]
    color = RATING_COLORS.get(rating, "#999999")

    st.markdown(
        f"""
        <div style="margin-top: 1rem; margin-bottom: 0.5rem;">
            <div style="background-color:#eee; border-radius:8px; height:22px; width:100%;">
                <div style="background-color:{color}; width:{(score/max_score)*100:.0f}%;
                            height:22px; border-radius:8px; transition: width 0.3s;"></div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        f"### Rating: <span style='color:{color}'>{rating}</span> "
        f"<span style='color:#888; font-size:1rem;'>({score}/{max_score})</span>",
        unsafe_allow_html=True,
    )

    if result["feedback"]:
        st.markdown("**Suggestions to improve:**")
        for tip in result["feedback"]:
            st.markdown(f"- {tip}")
    else:
        st.success("Great job! This is a strong password. ✅")

    with st.expander("What's being checked?"):
        st.markdown(
            """
            - **Length** — 8+ characters minimum, 16+ scores best
            - **Uppercase letters** (A-Z)
            - **Lowercase letters** (a-z)
            - **Numbers** (0-9)
            - **Special characters** (!, @, #, $, etc.)
            - **Common weaknesses** — known common passwords, repeated
              characters (`aaaa`), and simple sequences (`1234`, `abcd`)
            """
        )
else:
    st.info("Start typing a password above to see its strength rating.")

st.divider()
st.caption("Built with Python + Streamlit · MIT Licensed · Arpit Sharma")
