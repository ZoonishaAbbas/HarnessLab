import sys
import traceback

try:
    import streamlit as st
    import pandas as pd
    import plotly.express as px
except Exception as e:
    sys.stderr.write(f"Required packages are missing: {e}\n")
    sys.exit(1)

def load_data() -> pd.DataFrame:
    """
    Load sample data. In a real application this could be replaced with
    database queries or API calls.
    """
    try:
        data = pd.DataFrame({
            "Category": ["A", "B", "C", "D"],
            "Value": [23, 45, 12, 67]
        })
        return data
    except Exception as exc:
        st.error(f"Error loading data: {exc}")
        return pd.DataFrame()

def create_bar_chart(df: pd.DataFrame) -> None:
    """
    Create a bar chart using Plotly Express.
    """
    try:
        fig = px.bar(df, x="Category", y="Value", title="Sample Bar Chart")
        st.plotly_chart(fig, use_container_width=True)
    except Exception as exc:
        st.error(f"Error creating chart: {exc}")

def main() -> None:
    """
    Main function to run the Streamlit dashboard.
    """
    st.set_page_config(page_title="Sample Dashboard", layout="wide")
    st.title("Sample Dashboard")

    with st.spinner("Loading data..."):
        df = load_data()

    if df.empty:
        st.warning("No data available to display.")
        return

    st.subheader("Data Overview")
    st.dataframe(df)

    st.subheader("Visualization")
    create_bar_chart(df)

    st.sidebar.header("About")
    st.sidebar.markdown(
        """
        This is a simple dashboard example built with Streamlit and Plotly.
        """
    )

if __name__ == "__main__":
    try:
        main()
    except Exception:
        st.error("An unexpected error occurred.")
        traceback.print_exc()