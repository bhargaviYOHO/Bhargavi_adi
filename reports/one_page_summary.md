# One-Page Summary of Findings: Employee Salary Analysis

## Problem Statement
Understand how employee salaries vary across departments and cities, and identify compensation spread and outliers to support fair pay review.

## Data Overview
- Source dataset: Cleaned employee dataset (clean_data.csv) after removing missing/invalid values and standardizing column names.
- Fields analysed: Record ID, department, city, and salary in INR.

## Three Key Insights
1. Department pay gap: Finance leads with the highest average salary (INR 90,000), while Sales records the lowest average pay.
2. Core salary cluster and upper outlier: Most salaries cluster between INR 45,000 and INR 75,000, with a top entry reaching INR 90,000.
3. City-level spread: Chennai shows a wide salary range (INR 30,000 to INR 75,000), whereas Mumbai reaches up to INR 90,000.

## Two Recommendations
1. Review entry-level / Sales pay bands: Benchmark lower-paying roles and Sales compensation against market medians so attrition risk stays low.
2. Standardise city & role pay grades: Define clear salary bands per role and city so wide spreads (such as in Chennai) reflect transparent experience levels.

## Limitations
- Small sample size & missing tenure/role columns: With a compact employee table and without tenure, seniority, or performance ratings, pay differences cannot be attributed to a single factor.
- Snapshot data: Figures reflect a static snapshot rather than multi-year hiring or appraisal history.
