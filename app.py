import streamlit as st
import pandas as pd
import plotly.express as px

# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------
st.set_page_config(
    page_title="Smart Analytics Tool",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Smart Analytics Tool")
st.markdown("Upload any CSV file and instantly analyze it.")

# --------------------------------------------------
# FILE UPLOAD
# --------------------------------------------------
uploaded_file = st.file_uploader(
    "Upload CSV File",
    type=["csv"]
)

if uploaded_file is not None:

    try:
        # --------------------------------------------------
        # LOAD DATA
        # --------------------------------------------------
        df = pd.read_csv(uploaded_file)

        st.success("✅ File Uploaded Successfully")

        # --------------------------------------------------
        # DATASET OVERVIEW
        # --------------------------------------------------
        st.header("📄 Dataset Overview")

        col1, col2, col3 = st.columns(3)

        col1.metric("Rows", df.shape[0])
        col2.metric("Columns", df.shape[1])
        col3.metric(
            "Missing Values",
            int(df.isnull().sum().sum())
        )

        st.dataframe(df.head())

        # --------------------------------------------------
        # COLUMN INFORMATION
        # --------------------------------------------------
        st.header("📋 Column Information")

        info_df = pd.DataFrame({
            "Column Name": df.columns,
            "Data Type": df.dtypes.astype(str)
        })

        st.dataframe(info_df)

        # --------------------------------------------------
        # MISSING VALUE ANALYSIS
        # --------------------------------------------------
        st.header("⚠ Missing Value Analysis")

        missing_df = pd.DataFrame({
            "Column": df.columns,
            "Missing Values": df.isnull().sum()
        })

        st.dataframe(missing_df)

        fig_missing = px.bar(
            missing_df,
            x="Column",
            y="Missing Values",
            title="Missing Values by Column"
        )

        st.plotly_chart(
            fig_missing,
            use_container_width=True
        )

        # --------------------------------------------------
        # STATISTICAL SUMMARY
        # --------------------------------------------------
        st.header("📈 Statistical Summary")

        st.dataframe(
            df.describe(include="all")
        )

        # --------------------------------------------------
        # IDENTIFY COLUMN TYPES
        # --------------------------------------------------
        numeric_cols = df.select_dtypes(
            include=["number"]
        ).columns.tolist()

        categorical_cols = df.select_dtypes(
            include=["object"]
        ).columns.tolist()

        # --------------------------------------------------
        # DYNAMIC VISUALIZATION 1
        # --------------------------------------------------
        st.header("📊 Dynamic Histogram")

        if len(numeric_cols) > 0:

            hist_col = st.selectbox(
                "Select Numeric Column",
                numeric_cols
            )

            fig_hist = px.histogram(
                df,
                x=hist_col,
                nbins=30,
                title=f"Distribution of {hist_col}"
            )

            st.plotly_chart(
                fig_hist,
                use_container_width=True
            )

        # --------------------------------------------------
        # DYNAMIC VISUALIZATION 2
        # --------------------------------------------------
        st.header("📦 Dynamic Box Plot")

        if len(numeric_cols) > 0:

            box_col = st.selectbox(
                "Select Column",
                numeric_cols,
                key="box"
            )

            fig_box = px.box(
                df,
                y=box_col,
                title=f"Box Plot of {box_col}"
            )

            st.plotly_chart(
                fig_box,
                use_container_width=True
            )

        # --------------------------------------------------
        # DYNAMIC VISUALIZATION 3
        # --------------------------------------------------
        st.header("📉 Dynamic Bar Chart")

        if len(categorical_cols) > 0:

            cat_col = st.selectbox(
                "Select Categorical Column",
                categorical_cols
            )

            top_values = (
                df[cat_col]
                .astype(str)
                .value_counts()
                .head(10)
            )

            fig_bar = px.bar(
                x=top_values.index,
                y=top_values.values,
                labels={
                    "x": cat_col,
                    "y": "Count"
                },
                title=f"Top Values in {cat_col}"
            )

            st.plotly_chart(
                fig_bar,
                use_container_width=True
            )

        # --------------------------------------------------
        # NETFLIX SPECIAL ANALYSIS
        # --------------------------------------------------
        if "type" in df.columns:

            st.header("🎬 Movies vs TV Shows")

            fig_type = px.pie(
                df,
                names="type",
                title="Content Type Distribution"
            )

            st.plotly_chart(
                fig_type,
                use_container_width=True
            )

        if "release_year" in df.columns:

            st.header("📅 Content Growth Over Years")

            year_df = (
                df.groupby("release_year")
                .size()
                .reset_index(name="count")
            )

            fig_year = px.line(
                year_df,
                x="release_year",
                y="count",
                markers=True
            )

            st.plotly_chart(
                fig_year,
                use_container_width=True
            )

        if "country" in df.columns:

            st.header("🌎 Top Countries")

            country_counts = (
                df["country"]
                .fillna("Unknown")
                .value_counts()
                .head(10)
            )

            fig_country = px.bar(
                x=country_counts.index,
                y=country_counts.values,
                labels={
                    "x": "Country",
                    "y": "Count"
                }
            )

            st.plotly_chart(
                fig_country,
                use_container_width=True
            )

        # --------------------------------------------------
        # CORRELATION HEATMAP
        # --------------------------------------------------
        if len(numeric_cols) >= 2:

            st.header("🔥 Correlation Heatmap")

            corr = df[numeric_cols].corr()

            fig_corr = px.imshow(
                corr,
                text_auto=True,
                aspect="auto"
            )

            st.plotly_chart(
                fig_corr,
                use_container_width=True
            )

        # --------------------------------------------------
        # DOWNLOAD CSV
        # --------------------------------------------------
        st.header("⬇ Download Dataset")

        csv = df.to_csv(index=False)

        st.download_button(
            label="Download Processed CSV",
            data=csv,
            file_name="processed_dataset.csv",
            mime="text/csv"
        )

    except Exception as e:
        st.error(f"Error: {e}")

else:
    st.info("📂 Upload a CSV file to start analysis.")
