import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os

# ============================================================
# STUDENT DATA ANALYSIS AND FILE MANAGEMENT APPLICATION
# Streamlit + Pandas + NumPy + Matplotlib
# ============================================================

st.set_page_config(
    page_title="Student Data Analysis",
    page_icon="🎓",
    layout="wide"
)

_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(_DIR, "students.csv")
TEXT_FILE = os.path.join(_DIR, "students.txt")

COLUMNS = [
    "S.No", "Name", "Department", "Semester",
    "Mark1", "Mark2", "Mark3", "Total", "Average"
]


# ============================================================
# HELPER FUNCTIONS
# ============================================================

def create_sample_file():
    """Create a sample CSV file if one does not exist."""
    if not os.path.exists(DATA_FILE):
        sample = pd.DataFrame([
            [1, "Rahul", "BCA", 5, 78, 82, 75, 235, 78.33],
            [2, "Priya", "BCA", 5, 88, 91, 86, 265, 88.33],
            [3, "Arjun", "BBA", 4, 67, 72, 70, 209, 69.67],
            [4, "Sneha", "BCA", 6, 92, 89, 95, 276, 92.00],
            [5, "Karan", "BCom", 3, 55, 64, 60, 179, 59.67],
        ], columns=COLUMNS)
        sample.to_csv(DATA_FILE, index=False)


def load_data():
    """Read CSV and safely handle missing values."""
    if not os.path.exists(DATA_FILE):
        return pd.DataFrame(columns=COLUMNS)

    df = pd.read_csv(DATA_FILE)

    # Add missing columns if necessary
    for col in COLUMNS:
        if col not in df.columns:
            if col in ["Mark1", "Mark2", "Mark3", "Total", "Average", "S.No", "Semester"]:
                df[col] = 0
            else:
                df[col] = ""

    df = df[COLUMNS]

    numeric_cols = [
        "S.No", "Semester", "Mark1", "Mark2",
        "Mark3", "Total", "Average"
    ]

    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    # Handle missing numerical values
    df[numeric_cols] = df[numeric_cols].fillna(0)

    # Handle missing text values
    df["Name"] = df["Name"].fillna("")
    df["Department"] = df["Department"].fillna("Unknown")

    return df


def save_data(df):
    """Write DataFrame to CSV."""
    df.to_csv(DATA_FILE, index=False)


def update_calculations(df):
    """Calculate Total and Average marks."""
    if len(df) > 0:
        df["Total"] = df[["Mark1", "Mark2", "Mark3"]].sum(axis=1)
        df["Average"] = df["Total"] / 3
        df["Average"] = df["Average"].round(2)
    return df


def save_text_file(df):
    """Create a simple text file containing student records."""
    with open(TEXT_FILE, "w", encoding="utf-8") as f:
        f.write("STUDENT RECORDS\n")
        f.write("=" * 70 + "\n")

        for _, row in df.iterrows():
            f.write(
                f"S.No: {int(row['S.No'])} | "
                f"Name: {row['Name']} | "
                f"Department: {row['Department']} | "
                f"Semester: {int(row['Semester'])} | "
                f"Marks: {int(row['Mark1'])}, "
                f"{int(row['Mark2'])}, "
                f"{int(row['Mark3'])} | "
                f"Total: {int(row['Total'])} | "
                f"Average: {row['Average']:.2f}\n"
            )


def display_dataframe(df):
    st.dataframe(df, use_container_width=True, hide_index=True)


# Create initial CSV
create_sample_file()


# ============================================================
# TITLE
# ============================================================

st.title("🎓 Student Data Analysis and File Management")
st.caption("Streamlit • Pandas • NumPy • Visualization")


# ============================================================
# SIDEBAR
# ============================================================

st.sidebar.header("Navigation")

option = st.sidebar.selectbox(
    "Select Section",
    [
        "Dashboard",
        "File Operations",
        "Pandas Operations",
        "NumPy Operations",
        "Conditions & Filters",
        "Department & Semester",
        "Visualization"
    ]
)


# ============================================================
# LOAD DATA
# ============================================================

df = load_data()


# ============================================================
# 1. DASHBOARD
# ============================================================

if option == "Dashboard":

    st.header("Student Dashboard")

    if df.empty:
        st.warning("No student records available.")
    else:
        col1, col2, col3, col4 = st.columns(4)

        col1.metric("Students", len(df))
        col2.metric("Average", f"{df['Average'].mean():.2f}")
        col3.metric("Highest", f"{df['Total'].max():.0f}")
        col4.metric("Lowest", f"{df['Total'].min():.0f}")

        st.subheader("Student Records")
        display_dataframe(df)

        st.subheader("Top Students")
        top = df.sort_values("Total", ascending=False).head(5)
        display_dataframe(top)


# ============================================================
# 2. FILE OPERATIONS
# ============================================================

elif option == "File Operations":

    st.header("File Operations")

    task = st.selectbox(
        "Select Task",
        [
            "Add Student",
            "Read CSV File",
            "Upload CSV File",
            "Create Text File",
            "Read Text File",
            "Search Student",
            "Update Student",
            "Delete Student",
            "Save CSV File"
        ]
    )

    # --------------------------------------------------------
    # ADD STUDENT
    # --------------------------------------------------------

    if task == "Add Student":

        st.subheader("Add Student Record")

        col1, col2 = st.columns(2)

        with col1:
            name = st.text_input("Student Name")
            department = st.selectbox(
                "Department",
                ["BCA", "BBA", "BCom", "MCA", "MBA", "Other"]
            )

        with col2:
            semester = st.number_input(
                "Semester",
                min_value=1,
                max_value=8,
                value=1,
                step=1
            )

            mark1 = st.number_input(
                "Mark 1",
                min_value=0,
                max_value=100,
                value=0
            )

            mark2 = st.number_input(
                "Mark 2",
                min_value=0,
                max_value=100,
                value=0
            )

            mark3 = st.number_input(
                "Mark 3",
                min_value=0,
                max_value=100,
                value=0
            )

        total = mark1 + mark2 + mark3
        average = total / 3

        st.write("Total Marks:", total)
        st.write("Average Marks:", round(average, 2))

        if st.button("Save Student", type="primary"):

            if name.strip() == "":
                st.warning("Please enter student name.")
            else:
                if len(df) > 0:
                    sno = int(df["S.No"].max()) + 1
                else:
                    sno = 1

                new_student = pd.DataFrame([{
                    "S.No": sno,
                    "Name": name.strip(),
                    "Department": department,
                    "Semester": semester,
                    "Mark1": mark1,
                    "Mark2": mark2,
                    "Mark3": mark3,
                    "Total": total,
                    "Average": round(average, 2)
                }])

                df = pd.concat(
                    [df, new_student],
                    ignore_index=True
                )

                save_data(df)
                st.success("Student data saved successfully.")
                st.rerun()

    # --------------------------------------------------------
    # READ CSV
    # --------------------------------------------------------

    elif task == "Read CSV File":

        st.subheader("Read and Display CSV File")

        if os.path.exists(DATA_FILE):
            df = load_data()
            display_dataframe(df)
            st.write("Number of Students:", len(df))
        else:
            st.warning("CSV file does not exist.")

    # --------------------------------------------------------
    # UPLOAD CSV
    # --------------------------------------------------------

    elif task == "Upload CSV File":

        st.subheader("Upload Student CSV")

        uploaded_file = st.file_uploader(
            "Choose a CSV file",
            type=["csv"]
        )

        if uploaded_file is not None:

            uploaded_df = pd.read_csv(uploaded_file)

            st.write("Uploaded Data")
            display_dataframe(uploaded_df)

            st.write("Shape:", uploaded_df.shape)

            if st.button("Use Uploaded Data"):

                uploaded_df = uploaded_df.copy()

                # Map common column names
                rename_map = {}
                if "Marks" in uploaded_df.columns:
                    rename_map["Marks"] = "Mark1"

                uploaded_df.rename(
                    columns=rename_map,
                    inplace=True
                )

                for col in COLUMNS:
                    if col not in uploaded_df.columns:
                        if col in ["Mark1", "Mark2", "Mark3"]:
                            uploaded_df[col] = 0
                        elif col in ["Total", "Average"]:
                            uploaded_df[col] = 0
                        elif col == "S.No":
                            uploaded_df[col] = range(
                                1, len(uploaded_df) + 1
                            )
                        elif col == "Semester":
                            uploaded_df[col] = 1
                        else:
                            uploaded_df[col] = "Unknown"

                uploaded_df = uploaded_df[COLUMNS]
                uploaded_df = update_calculations(uploaded_df)
                save_data(uploaded_df)

                st.success("Uploaded CSV saved successfully.")
                st.rerun()

    # --------------------------------------------------------
    # CREATE TEXT FILE
    # --------------------------------------------------------

    elif task == "Create Text File":

        st.subheader("Create Student Text File")

        if df.empty:
            st.warning("No student data available.")
        else:
            save_text_file(df)

            with open(TEXT_FILE, "r", encoding="utf-8") as f:
                text_data = f.read()

            st.text_area(
                "Student Text File",
                text_data,
                height=250
            )

            st.download_button(
                "Download TXT File",
                data=text_data,
                file_name=TEXT_FILE,
                mime="text/plain"
            )

    # --------------------------------------------------------
    # READ TEXT FILE
    # --------------------------------------------------------

    elif task == "Read Text File":

        st.subheader("Read Student Text File")

        if os.path.exists(TEXT_FILE):

            with open(TEXT_FILE, "r", encoding="utf-8") as f:
                text_data = f.read()

            st.text_area(
                "Parsed Text Data",
                text_data,
                height=300
            )
        else:
            st.warning("Text file does not exist. Create it first.")

    # --------------------------------------------------------
    # SEARCH
    # --------------------------------------------------------

    elif task == "Search Student":

        st.subheader("Search Student")

        search_type = st.radio(
            "Search By",
            ["S.No", "Name"]
        )

        if search_type == "S.No":

            search_sno = st.number_input(
                "Enter S.No",
                min_value=1,
                step=1
            )

            if st.button("Search by S.No"):

                result = df[df["S.No"] == search_sno]

                if not result.empty:
                    st.success("Student Found")
                    display_dataframe(result)
                else:
                    st.warning("Student not found.")

        else:

            search_name = st.text_input("Enter Student Name")

            if st.button("Search by Name"):

                result = df[
                    df["Name"].str.lower().str.contains(
                        search_name.lower(),
                        na=False
                    )
                ]

                if not result.empty:
                    st.success("Student Found")
                    display_dataframe(result)
                else:
                    st.warning("Student not found.")

    # --------------------------------------------------------
    # UPDATE
    # --------------------------------------------------------

    elif task == "Update Student":

        st.subheader("Update Student Marks")

        sno = st.number_input(
            "Enter S.No",
            min_value=1,
            step=1
        )

        new_mark1 = st.number_input(
            "New Mark 1",
            min_value=0,
            max_value=100,
            value=0
        )

        new_mark2 = st.number_input(
            "New Mark 2",
            min_value=0,
            max_value=100,
            value=0
        )

        new_mark3 = st.number_input(
            "New Mark 3",
            min_value=0,
            max_value=100,
            value=0
        )

        if st.button("Update Student"):

            if sno in df["S.No"].values:

                df.loc[df["S.No"] == sno, "Mark1"] = new_mark1
                df.loc[df["S.No"] == sno, "Mark2"] = new_mark2
                df.loc[df["S.No"] == sno, "Mark3"] = new_mark3

                df = update_calculations(df)
                save_data(df)

                st.success("Student updated successfully.")
                st.rerun()

            else:
                st.warning("Student not found.")

    # --------------------------------------------------------
    # DELETE
    # --------------------------------------------------------

    elif task == "Delete Student":

        st.subheader("Delete Student")

        sno = st.number_input(
            "Enter S.No to Delete",
            min_value=1,
            step=1
        )

        if st.button("Delete Student"):

            if sno in df["S.No"].values:

                df = df[df["S.No"] != sno]
                save_data(df)

                st.success("Student deleted successfully.")
                st.rerun()

            else:
                st.warning("Student not found.")

    # --------------------------------------------------------
    # SAVE CSV
    # --------------------------------------------------------

    elif task == "Save CSV File":

        st.subheader("CSV File")

        df = update_calculations(df)
        save_data(df)

        csv_data = df.to_csv(index=False)

        st.download_button(
            "Download Student CSV",
            data=csv_data,
            file_name="students.csv",
            mime="text/csv"
        )

        display_dataframe(df)


# ============================================================
# 3. PANDAS OPERATIONS
# ============================================================

elif option == "Pandas Operations":

    st.header("Pandas Operations")

    if df.empty:
        st.warning("No student records available.")
    else:

        task = st.selectbox(
            "Select Pandas Operation",
            [
                "Display Data",
                "Data Information",
                "Average Marks",
                "Total Marks",
                "Highest Marks",
                "Lowest Marks",
                "Sort Students",
                "Top Students",
                "Student Count",
                "Remove Duplicates",
                "Handle Missing Values"
            ]
        )

        if task == "Display Data":

            display_dataframe(df)

        elif task == "Data Information":

            st.write("Shape:", df.shape)
            st.write("Columns:", list(df.columns))

            st.subheader("Data Types")
            st.write(df.dtypes)

            st.subheader("Statistical Summary")
            st.dataframe(
                df.describe(),
                use_container_width=True
            )

        elif task == "Average Marks":

            st.write(
                "Average Total Marks:",
                round(df["Total"].mean(), 2)
            )

            st.write(
                "Average Percentage:",
                round(df["Average"].mean(), 2)
            )

        elif task == "Total Marks":

            st.write(
                "Sum of All Student Total Marks:",
                df["Total"].sum()
            )

        elif task == "Highest Marks":

            highest = df["Total"].max()

            st.write("Highest Total Marks:", highest)

            display_dataframe(
                df[df["Total"] == highest]
            )

        elif task == "Lowest Marks":

            lowest = df["Total"].min()

            st.write("Lowest Total Marks:", lowest)

            display_dataframe(
                df[df["Total"] == lowest]
            )

        elif task == "Sort Students":

            ascending = st.checkbox(
                "Sort Ascending",
                value=False
            )

            result = df.sort_values(
                "Total",
                ascending=ascending
            )

            display_dataframe(result)

        elif task == "Top Students":

            number = st.number_input(
                "Number of Students",
                min_value=1,
                max_value=len(df),
                value=min(3, len(df))
            )

            result = df.sort_values(
                "Total",
                ascending=False
            ).head(number)

            display_dataframe(result)

        elif task == "Student Count":

            st.write("Total Students:", len(df))

            st.write(
                "Department Count:"
            )

            st.dataframe(
                df["Department"].value_counts()
            )

        elif task == "Remove Duplicates":

            duplicate_count = df.duplicated().sum()

            st.write(
                "Duplicate Records:",
                duplicate_count
            )

            if st.button("Remove Duplicate Records"):

                new_df = df.drop_duplicates()
                save_data(new_df)

                st.success(
                    "Duplicate records removed."
                )
                st.rerun()

        elif task == "Handle Missing Values":

            st.subheader("Missing Value Analysis")

            missing = df.isnull().sum()

            st.dataframe(
                missing.rename("Missing Values")
            )

            if missing.sum() == 0:
                st.success("No missing values found.")
            else:
                cleaned = df.copy()

                cleaned["Name"] = cleaned["Name"].fillna("Unknown")
                cleaned["Department"] = cleaned["Department"].fillna("Unknown")

                numeric_cols = [
                    "Semester", "Mark1", "Mark2",
                    "Mark3", "Total", "Average"
                ]

                cleaned[numeric_cols] = cleaned[numeric_cols].fillna(0)

                if st.button("Fill Missing Values"):

                    cleaned = update_calculations(cleaned)
                    save_data(cleaned)

                    st.success("Missing values handled.")
                    st.rerun()


# ============================================================
# 4. NUMPY OPERATIONS
# ============================================================

elif option == "NumPy Operations":

    st.header("NumPy Operations")

    if df.empty:
        st.warning("No student records available.")
    else:

        marks = np.array(
            df["Total"].to_numpy(),
            dtype=float
        )

        average_marks = np.array(
            df["Average"].to_numpy(),
            dtype=float
        )

        st.subheader("NumPy Array")

        st.write("Total Marks Array:")
        st.write(marks)

        task = st.selectbox(
            "Select NumPy Operation",
            [
                "Array",
                "Sum",
                "Mean",
                "Minimum",
                "Maximum",
                "Standard Deviation",
                "Median",
                "Percentage",
                "Array Filtering",
                "Set Operations"
            ]
        )

        if task == "Array":

            st.write("NumPy Array:", marks)

        elif task == "Sum":

            st.write("Sum:", np.sum(marks))

        elif task == "Mean":

            st.write("Mean:", np.mean(marks))

        elif task == "Minimum":

            st.write("Minimum:", np.min(marks))

        elif task == "Maximum":

            st.write("Maximum:", np.max(marks))

        elif task == "Standard Deviation":

            st.write(
                "Standard Deviation:",
                round(np.std(marks), 2)
            )

        elif task == "Median":

            st.write(
                "Median:",
                np.median(marks)
            )

        elif task == "Percentage":

            # Total is out of 300
            percentage = (marks / 300) * 100

            st.write(
                "Percentage Array:",
                np.round(percentage, 2)
            )

        elif task == "Array Filtering":

            limit = st.number_input(
                "Enter Marks Limit",
                min_value=0,
                max_value=300,
                value=200
            )

            filtered = marks[marks >= limit]

            st.write(
                "Marks greater than or equal to limit:"
            )
            st.write(filtered)

        elif task == "Set Operations":

            st.subheader("NumPy Set Operations")

            first = np.array(
                df["Mark1"].dropna(),
                dtype=int
            )

            second = np.array(
                df["Mark2"].dropna(),
                dtype=int
            )

            st.write("Mark1 Array:", first)
            st.write("Mark2 Array:", second)

            st.write(
                "Union:",
                np.union1d(first, second)
            )

            st.write(
                "Intersection:",
                np.intersect1d(first, second)
            )

            st.write(
                "Difference:",
                np.setdiff1d(first, second)
            )


# ============================================================
# 5. CONDITIONS AND FILTERS
# ============================================================

elif option == "Conditions & Filters":

    st.header("Conditions and Filters")

    if df.empty:
        st.warning("No student records available.")
    else:

        task = st.selectbox(
            "Select Condition",
            [
                "Marks Greater Than",
                "Marks Less Than",
                "Marks Between",
                "Pass / Fail",
                "Students Above Average",
                "Department Filter",
                "Semester Filter"
            ]
        )

        if task == "Marks Greater Than":

            value = st.number_input(
                "Enter Total Marks",
                min_value=0,
                max_value=300,
                value=150
            )

            result = df[df["Total"] > value]
            display_dataframe(result)

        elif task == "Marks Less Than":

            value = st.number_input(
                "Enter Total Marks",
                min_value=0,
                max_value=300,
                value=150
            )

            result = df[df["Total"] < value]
            display_dataframe(result)

        elif task == "Marks Between":

            minimum = st.number_input(
                "Minimum Marks",
                min_value=0,
                max_value=300,
                value=100
            )

            maximum = st.number_input(
                "Maximum Marks",
                min_value=0,
                max_value=300,
                value=200
            )

            if minimum > maximum:
                st.error("Minimum must be less than maximum.")
            else:
                result = df[
                    (df["Total"] >= minimum) &
                    (df["Total"] <= maximum)
                ]

                display_dataframe(result)

        elif task == "Pass / Fail":

            pass_mark = st.number_input(
                "Pass Marks",
                min_value=0,
                max_value=300,
                value=120
            )

            result = df.copy()

            result["Result"] = np.where(
                result["Total"] >= pass_mark,
                "Pass",
                "Fail"
            )

            display_dataframe(result)

        elif task == "Students Above Average":

            average = df["Total"].mean()

            st.write(
                "Class Average:",
                round(average, 2)
            )

            result = df[
                df["Total"] > average
            ]

            display_dataframe(result)

        elif task == "Department Filter":

            departments = sorted(
                df["Department"].dropna().unique()
            )

            selected = st.multiselect(
                "Select Department",
                departments,
                default=departments
            )

            result = df[
                df["Department"].isin(selected)
            ]

            display_dataframe(result)

        elif task == "Semester Filter":

            semesters = sorted(
                df["Semester"].dropna().unique()
            )

            selected = st.multiselect(
                "Select Semester",
                semesters,
                default=semesters
            )

            result = df[
                df["Semester"].isin(selected)
            ]

            display_dataframe(result)


# ============================================================
# 6. DEPARTMENT AND SEMESTER ANALYSIS
# ============================================================

elif option == "Department & Semester":

    st.header("Department and Semester Analysis")

    if df.empty:
        st.warning("No student records available.")
    else:

        task = st.selectbox(
            "Select Analysis",
            [
                "Department Summary",
                "Semester Summary",
                "Department + Semester Filter",
                "GroupBy Department",
                "GroupBy Semester"
            ]
        )

        if task == "Department Summary":

            summary = df.groupby(
                "Department"
            ).agg(
                Students=("Name", "count"),
                Average_Marks=("Total", "mean"),
                Highest_Marks=("Total", "max")
            ).reset_index()

            summary["Average_Marks"] = summary[
                "Average_Marks"
            ].round(2)

            display_dataframe(summary)

        elif task == "Semester Summary":

            summary = df.groupby(
                "Semester"
            ).agg(
                Students=("Name", "count"),
                Average_Marks=("Total", "mean"),
                Highest_Marks=("Total", "max")
            ).reset_index()

            summary["Average_Marks"] = summary[
                "Average_Marks"
            ].round(2)

            display_dataframe(summary)

        elif task == "Department + Semester Filter":

            departments = sorted(
                df["Department"].unique()
            )

            selected_department = st.selectbox(
                "Department",
                departments
            )

            semesters = sorted(
                df[
                    df["Department"] == selected_department
                ]["Semester"].unique()
            )

            selected_semester = st.selectbox(
                "Semester",
                semesters
            )

            result = df[
                (df["Department"] == selected_department) &
                (df["Semester"] == selected_semester)
            ]

            display_dataframe(result)

        elif task == "GroupBy Department":

            result = df.groupby(
                "Department"
            )["Total"].mean().round(2)

            st.write(result)

        elif task == "GroupBy Semester":

            result = df.groupby(
                "Semester"
            )["Total"].mean().round(2)

            st.write(result)


# ============================================================
# 7. VISUALIZATION
# ============================================================

elif option == "Visualization":

    st.header("Student Performance Visualization")

    if df.empty:
        st.warning("No student records available.")
    else:

        chart = st.selectbox(
            "Select Chart",
            [
                "Bar Chart",
                "Line Chart",
                "Pie Chart",
                "Histogram",
                "Department Average"
            ]
        )

        # ----------------------------------------------------
        # BAR CHART
        # ----------------------------------------------------

        if chart == "Bar Chart":

            st.subheader("Student Total Marks - Bar Chart")

            chart_df = df.set_index("Name")["Total"]

            st.bar_chart(chart_df)

        # ----------------------------------------------------
        # LINE CHART
        # ----------------------------------------------------

        elif chart == "Line Chart":

            st.subheader("Student Total Marks - Line Chart")

            chart_df = df.set_index("Name")["Total"]

            st.line_chart(chart_df)

        # ----------------------------------------------------
        # PIE CHART
        # ----------------------------------------------------

        elif chart == "Pie Chart":

            st.subheader("Students by Department")

            counts = df["Department"].value_counts()

            fig, ax = plt.subplots()

            ax.pie(
                counts.values,
                labels=counts.index,
                autopct="%1.1f%%"
            )

            ax.set_title("Department Distribution")

            st.pyplot(fig)

        # ----------------------------------------------------
        # HISTOGRAM
        # ----------------------------------------------------

        elif chart == "Histogram":

            st.subheader("Distribution of Total Marks")

            fig, ax = plt.subplots()

            ax.hist(
                df["Total"],
                bins=5
            )

            ax.set_xlabel("Total Marks")
            ax.set_ylabel("Number of Students")
            ax.set_title("Marks Distribution")

            st.pyplot(fig)

        # ----------------------------------------------------
        # DEPARTMENT AVERAGE
        # ----------------------------------------------------

        elif chart == "Department Average":

            st.subheader("Average Marks by Department")

            department_avg = df.groupby(
                "Department"
            )["Total"].mean().round(2)

            st.bar_chart(department_avg)


# ============================================================
# FOOTER
# ============================================================

st.sidebar.markdown("---")
st.sidebar.info(
    "Student Data Analysis Application\n\n"
    "Built using Streamlit, Pandas, NumPy and Matplotlib."
)