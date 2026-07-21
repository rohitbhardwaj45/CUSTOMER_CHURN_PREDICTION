import streamlit as st

def sidebar():

    st.sidebar.image("assets/logo.png", width=120)

    st.sidebar.markdown(
        "<h2 style='text-align:center;'>Customer Churn</h2>",
        unsafe_allow_html=True
    )

    st.sidebar.markdown("---")

    st.sidebar.success("👨‍💻 Developed by Rohit")

    st.sidebar.caption("B.Tech CSE")

    st.sidebar.markdown("---")

    st.sidebar.info("🤖 Random Forest")

    st.sidebar.info("📊 IBM Telco Dataset")

    st.sidebar.info("🎯 Accuracy : 82%")