from pathlib import Path
import streamlit as st

st.set_page_config(
    page_title="Employee Salary Analysis - Bonus Challenge",
    layout="wide",
)

st.title("Employee Salary Analysis — Two Key Charts")
st.write(
    "A compact Streamlit view highlighting department pay averages and the overall salary distribution in INR."
)

figures_dir = Path(__file__).resolve().parent / "reports" / "figures"

chart_1 = figures_dir / "01_bar_avg_salary_by_department.png"
chart_2 = figures_dir / "02_histogram_salary_distribution.png"

col1, col2 = st.columns(2)

with col1:
    st.subheader("1. Average Salary by Department")
    if chart_1.exists():
        st.image(str(chart_1), use_container_width=True)
    else:
        st.warning(f"Chart not found: {chart_1}")
    st.caption("Finance records the highest average salary (INR 90,000), while Sales is lowest.")

with col2:
    st.subheader("2. Salary Distribution Across Employees")
    if chart_2.exists():
        st.image(str(chart_2), use_container_width=True)
    else:
        st.warning(f"Chart not found: {chart_2}")
    st.caption("Most salaries cluster around INR 45,000 to INR 75,000, reaching up to INR 90,000.")
