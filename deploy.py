import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(page_title="Streamlit Widget Presentation & Demo", page_icon="🧩", layout="wide")

st.title("🧩 Streamlit Widget Presentation & Demo")
st.write("An interactive guide and demonstration of core Streamlit widgets.")

widgets = ["st.text_input", "st.slider", "st.selectbox", "st.file_uploader", "st.dataframe", "st.line_chart"]
selected_widget = st.sidebar.selectbox("Select Widget to Explore:", widgets)

if selected_widget == "st.text_input":
    st.header("1. Text Input (`st.text_input`)")
    
    st.markdown("""
    * **Name of the Widget:** Text Input
    * **Widget Usage:** Collects single-line text input from the user (e.g., names, search queries, passwords).
    * **Syntax:** `st.text_input(label, value="", max_chars=None, key=None, type="default")`
    * **Key Parameters:**
        * `label` *(str)*: Label displayed above the input field.
        * `value` *(str)*: Default text pre-filled in the text box.
        * `type` *(str)*: Either `"default"` or `"password"` to hide characters.
    """)
    
    st.subheader("Working Demo & Example")
    user_name = st.text_input("Enter your name:", value="Student")
    if user_name:
        st.success(f"Hello, {user_name}! Welcome to the demo.")

elif selected_widget == "st.slider":
    st.header("2. Slider (`st.slider`)")
    
    st.markdown("""
    * **Name of the Widget:** Slider
    * **Widget Usage:** Allows users to select a numeric value or range by sliding a knob along a scale.
    * **Syntax:** `st.slider(label, min_value=None, max_value=None, value=None, step=None)`
    * **Key Parameters:**
        * `label` *(str)*: Description of the slider.
        * `min_value` & `max_value`: Minimum and maximum numerical bounds.
        * `value`: Initial default value or tuple for a range slider.
        * `step`: Incremental step value.
    """)
    
    st.subheader("Working Demo & Example")
    age = st.slider("Select your age:", min_value=1, max_value=100, value=20)
    st.info(f"Selected Age: {age} years old")

elif selected_widget == "st.selectbox":
    st.header("3. Selectbox (`st.selectbox`)")
    
    st.markdown("""
    * **Name of the Widget:** Selectbox
    * **Widget Usage:** Displays a drop-down menu for selecting a single item from a list of options.
    * **Syntax:** `st.selectbox(label, options, index=0, key=None)`
    * **Key Parameters:**
        * `label` *(str)*: Label for the dropdown menu.
        * `options` *(list/tuple)*: List of choices to display in the dropdown.
        * `index` *(int)*: Index of the pre-selected default option.
    """)
    
    st.subheader("Working Demo & Example")
    favorite_color = st.selectbox("Choose your favorite color:", ["Red", "Green", "Blue", "Yellow"])
    st.write(f"Your selected color is **{favorite_color}**.")

elif selected_widget == "st.file_uploader":
    st.header("4. File Uploader (`st.file_uploader`)")
    
    st.markdown("""
    * **Name of the Widget:** File Uploader
    * **Widget Usage:** Displays a file uploader widget to allow users to upload files (CSV, TXT, PNG, etc.).
    * **Syntax:** `st.file_uploader(label, type=None, accept_multiple_files=False, key=None)`
    * **Key Parameters:**
        * `label` *(str)*: Instruction label for uploading files.
        * `type` *(list/str)*: Allowed file extensions (e.g., `["csv"]`).
        * `accept_multiple_files` *(bool)*: Whether to allow uploading multiple files at once.
    """)
    
    st.subheader("Working Demo & Example")
    uploaded_file = st.file_uploader("Upload your CSV file here for demo:", type=["csv"])
    if uploaded_file is not None:
        df_uploaded = pd.read_csv(uploaded_file)
        st.success("File uploaded successfully!")
        st.dataframe(df_uploaded)
        
        if "Status" in df_uploaded.columns:
            st.subheader("📊 Pass / Fail Breakdown")
            status_counts = df_uploaded["Status"].value_counts()
            col1, col2, col3 = st.columns(3)
            col1.metric("Passed", status_counts.get("Passed", 0))
            col2.metric("Failed", status_counts.get("Failed", 0))
            col3.metric("Conditional Pass", status_counts.get("Conditional Pass", 0))
            st.bar_chart(status_counts)
    else:
        st.info("Please upload a CSV file (e.g., demo_data.csv) to preview data.")

elif selected_widget == "st.dataframe":
    st.header("5. Dataframe (`st.dataframe`)")
    
    st.markdown("""
    * **Name of the Widget:** Dataframe
    * **Widget Usage:** Displays an interactive table with sorting, resizing, and scrolling capabilities.
    * **Syntax:** `st.dataframe(data=None, width=None, height=None, use_container_width=False)`
    * **Key Parameters:**
        * `data`: Pandas DataFrame, NumPy array, or iterable object.
        * `use_container_width` *(bool)*: Fits the table width to the container layout.
    """)
    
    st.subheader("Working Demo & Example")
    df = pd.DataFrame(
        np.random.randn(5, 3),
        columns=["Feature A", "Feature B", "Feature C"]
    )
    st.dataframe(df)

elif selected_widget == "st.line_chart":
    st.header("6. Line Chart (`st.line_chart`)")
    
    st.markdown("""
    * **Name of the Widget:** Line Chart
    * **Widget Usage:** Plots line graphs for numerical data series over time or index.
    * **Syntax:** `st.line_chart(data=None, x=None, y=None, width=0, height=0)`
    * **Key Parameters:**
        * `data`: Data to be plotted (Pandas DataFrame or dict).
        * `x` & `y`: Optional column names for X and Y axes.
    """)
    
    st.subheader("Working Demo & Example")
    chart_data = pd.DataFrame(
        np.random.randn(20, 3),
        columns=["Series 1", "Series 2", "Series 3"]
    )
    st.line_chart(chart_data)
