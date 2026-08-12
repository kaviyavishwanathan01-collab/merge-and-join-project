import streamlit as st
import pandas as pd


# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="CSV Merge & Join Tool",
    page_icon="🔀",
    layout="wide"
)


# =========================================================
# CUSTOM CSS
# =========================================================

st.markdown("""
<style>

.stApp {
    background-color: #000000;
    color: #b026ff;
}

h1, h2, h3, h4, h5, h6 {
    color: #b026ff !important;
}

p, label {
    color: #d8b4fe !important;
}

section[data-testid="stSidebar"] {
    background-color: #050505;
    border-right: 1px solid #7a1fff;
}

section[data-testid="stSidebar"] * {
    color: #d8b4fe !important;
}

.stButton > button {
    background-color: #7a1fff;
    color: white !important;
    border: none;
    border-radius: 8px;
    font-weight: bold;
}

.stButton > button:hover {
    background-color: #b026ff;
    color: black !important;
}

.stDownloadButton > button {
    background-color: #7a1fff;
    color: white !important;
    border-radius: 8px;
    font-weight: bold;
}

div[data-testid="stMetric"] {
    background-color: #0d0d0d;
    border: 1px solid #7a1fff;
    border-radius: 10px;
    padding: 15px;
}

div[data-testid="stMetricLabel"] {
    color: #d8b4fe !important;
}

div[data-testid="stMetricValue"] {
    color: #b026ff !important;
}

div[data-baseweb="select"] > div {
    background-color: #111111;
    border: 1px solid #7a1fff;
}

section[data-testid="stFileUploader"] {
    background-color: #0a0a0a;
    border: 1px solid #7a1fff;
    border-radius: 10px;
}

hr {
    border-color: #7a1fff;
}

</style>
""", unsafe_allow_html=True)


# =========================================================
# TITLE
# =========================================================

st.title("🔀 CSV Merge & Join Tool")

st.subheader(
    "Combine any two CSV datasets using Pandas"
)

st.markdown("---")


# =========================================================
# SIDEBAR
# =========================================================

st.sidebar.title("💜 MENU")

operation = st.sidebar.radio(
    "Select Operation",
    [
        "🏠 Home",
        "🔀 Merge",
        "🔗 Join"
    ]
)


# =========================================================
# HOME
# =========================================================

if operation == "🏠 Home":

    st.title("💜 Welcome")

    st.write(
        "This application allows you to merge or join "
        "any two CSV datasets."
    )

    st.markdown("---")

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("🔀 Merge")

        st.write(
            "Combine two datasets using "
            "`pandas.merge()`."
        )

        st.write("Supported types:")

        st.write(
            "• Inner Merge\n\n"
            "• Left Merge\n\n"
            "• Right Merge\n\n"
            "• Outer Merge"
        )

    with col2:

        st.subheader("🔗 Join")

        st.write(
            "Combine two datasets using "
            "`DataFrame.join()`."
        )

        st.write("Supported types:")

        st.write(
            "• Inner Join\n\n"
            "• Left Join\n\n"
            "• Right Join\n\n"
            "• Outer Join"
        )

    st.markdown("---")

    st.info(
        "💡 Upload any two CSV files from the Merge "
        "or Join section."
    )


# =========================================================
# MERGE
# =========================================================

elif operation == "🔀 Merge":

    st.header("🔀 Merge Two CSV Datasets")

    st.write(
        "Upload any two CSV datasets and select "
        "a common column."
    )

    st.markdown("---")


    # -----------------------------------------------------
    # FILE UPLOAD
    # -----------------------------------------------------

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("📂 Dataset 1")

        file1 = st.file_uploader(
            "Upload First CSV File",
            type=["csv"],
            key="merge_file1"
        )

    with col2:

        st.subheader("📂 Dataset 2")

        file2 = st.file_uploader(
            "Upload Second CSV File",
            type=["csv"],
            key="merge_file2"
        )


    # -----------------------------------------------------
    # PROCESS FILES
    # -----------------------------------------------------

    if file1 is not None and file2 is not None:

        try:

            df1 = pd.read_csv(file1)
            df2 = pd.read_csv(file2)

            st.success(
                "✅ Both CSV files uploaded successfully!"
            )


            # -------------------------------------------------
            # FILE NAMES
            # -------------------------------------------------

            st.markdown("---")

            st.subheader("📁 Uploaded Files")

            col1, col2 = st.columns(2)

            with col1:
                st.write(
                    f"**Dataset 1:** `{file1.name}`"
                )

            with col2:
                st.write(
                    f"**Dataset 2:** `{file2.name}`"
                )


            # -------------------------------------------------
            # DATA PREVIEW
            # -------------------------------------------------

            st.markdown("---")

            st.subheader("👀 Dataset Preview")

            tab1, tab2 = st.tabs(
                [
                    "📂 Dataset 1",
                    "📂 Dataset 2"
                ]
            )

            with tab1:

                st.dataframe(
                    df1,
                    use_container_width=True
                )

            with tab2:

                st.dataframe(
                    df2,
                    use_container_width=True
                )


            # -------------------------------------------------
            # BEFORE MERGE
            # -------------------------------------------------

            st.markdown("---")

            st.subheader("📊 Before Merge")

            col1, col2 = st.columns(2)

            with col1:

                st.metric(
                    "Dataset 1 Rows",
                    df1.shape[0]
                )

                st.metric(
                    "Dataset 1 Columns",
                    df1.shape[1]
                )

            with col2:

                st.metric(
                    "Dataset 2 Rows",
                    df2.shape[0]
                )

                st.metric(
                    "Dataset 2 Columns",
                    df2.shape[1]
                )


            # -------------------------------------------------
            # COMMON COLUMNS
            # -------------------------------------------------

            common_columns = (
                df1.columns
                .intersection(df2.columns)
                .tolist()
            )

            st.markdown("---")

            st.subheader("🔑 Common Columns")

            if len(common_columns) == 0:

                st.error(
                    "❌ No common columns found between "
                    "the two datasets."
                )

            else:

                st.success(
                    f"✅ {len(common_columns)} common "
                    "column(s) found."
                )

                st.write(
                    ", ".join(common_columns)
                )


                # -------------------------------------------------
                # SELECT COLUMN
                # -------------------------------------------------

                merge_column = st.selectbox(
                    "Select Matching Column",
                    common_columns
                )


                # -------------------------------------------------
                # MERGE TYPE
                # -------------------------------------------------

                merge_type = st.selectbox(
                    "Select Merge Type",
                    [
                        "inner",
                        "left",
                        "right",
                        "outer"
                    ]
                )


                # -------------------------------------------------
                # MERGE BUTTON
                # -------------------------------------------------

                if st.button(
                    "🔀 Perform Merge",
                    use_container_width=True
                ):

                    result = pd.merge(
                        df1,
                        df2,
                        on=merge_column,
                        how=merge_type
                    )


                    st.success(
                        "✅ Merge completed successfully!"
                    )


                    # -------------------------------------------------
                    # AFTER MERGE
                    # -------------------------------------------------

                    st.markdown("---")

                    st.subheader("📊 After Merge")

                    col1, col2, col3 = st.columns(3)

                    with col1:

                        st.metric(
                            "Rows",
                            result.shape[0]
                        )

                    with col2:

                        st.metric(
                            "Columns",
                            result.shape[1]
                        )

                    with col3:

                        st.metric(
                            "Merge Type",
                            merge_type.upper()
                        )


                    # -------------------------------------------------
                    # RESULT
                    # -------------------------------------------------

                    st.markdown("---")

                    st.subheader("📋 Merged Dataset")

                    st.dataframe(
                        result,
                        use_container_width=True
                    )


                    # -------------------------------------------------
                    # DOWNLOAD
                    # -------------------------------------------------

                    csv = result.to_csv(
                        index=False
                    ).encode("utf-8")

                    st.download_button(
                        "💾 Download Merged CSV",
                        csv,
                        "merged_dataset.csv",
                        "text/csv",
                        use_container_width=True
                    )


        except Exception as e:

            st.error(
                f"❌ Error: {e}"
            )


# =========================================================
# JOIN
# =========================================================

elif operation == "🔗 Join":

    st.header("🔗 Join Two CSV Datasets")

    st.write(
        "Upload any two CSV datasets and select "
        "a common column."
    )

    st.markdown("---")


    # -----------------------------------------------------
    # FILE UPLOAD
    # -----------------------------------------------------

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("📂 Dataset 1")

        file1 = st.file_uploader(
            "Upload First CSV File",
            type=["csv"],
            key="join_file1"
        )

    with col2:

        st.subheader("📂 Dataset 2")

        file2 = st.file_uploader(
            "Upload Second CSV File",
            type=["csv"],
            key="join_file2"
        )


    # -----------------------------------------------------
    # PROCESS FILES
    # -----------------------------------------------------

    if file1 is not None and file2 is not None:

        try:

            df1 = pd.read_csv(file1)
            df2 = pd.read_csv(file2)

            st.success(
                "✅ Both CSV files uploaded successfully!"
            )


            # -------------------------------------------------
            # PREVIEW
            # -------------------------------------------------

            st.markdown("---")

            st.subheader("👀 Dataset Preview")

            tab1, tab2 = st.tabs(
                [
                    "📂 Dataset 1",
                    "📂 Dataset 2"
                ]
            )

            with tab1:

                st.dataframe(
                    df1,
                    use_container_width=True
                )

            with tab2:

                st.dataframe(
                    df2,
                    use_container_width=True
                )


            # -------------------------------------------------
            # BEFORE JOIN
            # -------------------------------------------------

            st.markdown("---")

            st.subheader("📊 Before Join")

            col1, col2 = st.columns(2)

            with col1:

                st.metric(
                    "Dataset 1 Rows",
                    df1.shape[0]
                )

                st.metric(
                    "Dataset 1 Columns",
                    df1.shape[1]
                )

            with col2:

                st.metric(
                    "Dataset 2 Rows",
                    df2.shape[0]
                )

                st.metric(
                    "Dataset 2 Columns",
                    df2.shape[1]
                )


            # -------------------------------------------------
            # COMMON COLUMNS
            # -------------------------------------------------

            common_columns = (
                df1.columns
                .intersection(df2.columns)
                .tolist()
            )

            st.markdown("---")

            st.subheader("🔑 Common Columns")

            if len(common_columns) == 0:

                st.error(
                    "❌ No common columns found between "
                    "the two datasets."
                )

            else:

                st.success(
                    f"✅ {len(common_columns)} common "
                    "column(s) found."
                )

                st.write(
                    ", ".join(common_columns)
                )


                # -------------------------------------------------
                # SELECT COLUMN
                # -------------------------------------------------

                join_column = st.selectbox(
                    "Select Matching Column",
                    common_columns
                )


                # -------------------------------------------------
                # JOIN TYPE
                # -------------------------------------------------

                join_type = st.selectbox(
                    "Select Join Type",
                    [
                        "inner",
                        "left",
                        "right",
                        "outer"
                    ]
                )


                # -------------------------------------------------
                # JOIN BUTTON
                # -------------------------------------------------

                if st.button(
                    "🔗 Perform Join",
                    use_container_width=True
                ):

                    result = (
                        df1
                        .set_index(join_column)
                        .join(
                            df2.set_index(join_column),
                            how=join_type,
                            lsuffix="_dataset1",
                            rsuffix="_dataset2"
                        )
                        .reset_index()
                    )


                    st.success(
                        "✅ Join completed successfully!"
                    )


                    # -------------------------------------------------
                    # AFTER JOIN
                    # -------------------------------------------------

                    st.markdown("---")

                    st.subheader("📊 After Join")

                    col1, col2, col3 = st.columns(3)

                    with col1:

                        st.metric(
                            "Rows",
                            result.shape[0]
                        )

                    with col2:

                        st.metric(
                            "Columns",
                            result.shape[1]
                        )

                    with col3:

                        st.metric(
                            "Join Type",
                            join_type.upper()
                        )


                    # -------------------------------------------------
                    # RESULT
                    # -------------------------------------------------

                    st.markdown("---")

                    st.subheader("📋 Joined Dataset")

                    st.dataframe(
                        result,
                        use_container_width=True
                    )


                    # -------------------------------------------------
                    # DOWNLOAD
                    # -------------------------------------------------

                    csv = result.to_csv(
                        index=False
                    ).encode("utf-8")

                    st.download_button(
                        "💾 Download Joined CSV",
                        csv,
                        "joined_dataset.csv",
                        "text/csv",
                        use_container_width=True
                    )


        except Exception as e:

            st.error(
                f"❌ Error: {e}"
            )