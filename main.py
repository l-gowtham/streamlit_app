import streamlit as st
from streamlit_option_menu import option_menu

#st.title("My streamlit apps")
#st.header("my project")
#st.subheader("My title")

#sidebar
#st.sidebar.title("my project")
#st.sidebar.header("hello")

with st.sidebar:
    #st.title("Hi guys")
    data=option_menu(
        menu_title="My apps",
        options=["profile","Dataset","prediction","report"]
    )
if data=="Dataset":
    st.title("Datasetpages")
elif data=="prediction":
    st.title("my predictionpages")
elif data=="profile":
    st.title("my profile")
elif data=="report":
    st.title("my report")
#st.metric("Python","20","30%")