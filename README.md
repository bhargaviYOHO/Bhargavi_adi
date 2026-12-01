# Employee Data Analysis

Exploratory data analysis, data cleaning, visualisations, and reporting for employee compensation data.

## Project Structure
- cleaning.py / clean_data.csv - Data cleaning script and cleaned dataset
- notebooks/eda.ipynb - Exploratory analysis and 5 visualisations with insights
- reports/figures/ - Saved PNG charts (01 to 05)
- reports/one_page_summary.md - One-page summary of findings
- reports/eda.html - Exported notebook report

## How to Run the Project
1. Create and activate a virtual environment:
   python -m venv venv
   venv\Scripts\activate
2. Install dependencies:
   pip install -r requirements.txt
3. Run data cleaning (if starting from raw data):
   python cleaning.py
4. Run the notebook and export the HTML report:
   jupyter nbconvert --to html --execute --inplace notebooks/eda.ipynb --output ../reports/eda.html
