import streamlit as st
from streamlit_option_menu import option_menu

# st.title("My Streamlit Apps")
# st.header("My Project")
# st.subheader("My Title")

# Sidebar

# st.sidebar.title("My Title")
# st.sidebar.header("My Header")

with st.sidebar:
    data = option_menu(
        menu_title = "My Apps",
        options = ["Dataset","Prediction","Report"],
        icons = ["1-circle-fill","2-circle-fill","3-circle-fill"]
    )
if data == "Dataset":
    st.title("DataSet Pages")
    
elif data == "Prediction":
    st.title("My Prediction page")
elif data == "Report":
    st.title("Reporting")
# st.metric("Python", "20", "-30%")


