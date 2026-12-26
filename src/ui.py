import streamlit as st


def reset_query(query_key="query_input"):
    st.session_state[query_key] = ""
