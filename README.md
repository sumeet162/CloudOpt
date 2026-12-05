# CloudOpt – AI-Powered Cloud Cost Optimization Platform

## Overview
CloudOpt is a cloud cost optimization platform designed to analyze cloud resource usage, identify underutilized resources, estimate potential cost savings, and generate optimization recommendations.

The platform uses sample AWS resource data to demonstrate cloud cost analysis and resource optimization.

## Objectives
- Analyze cloud resource utilization.
- Identify idle and underutilized resources.
- Estimate potential monthly and yearly savings.
- Visualize cloud expenditure through interactive charts.
- Generate optimization recommendations.
- Provide downloadable optimization reports.

## Technologies Used
- Python
- Streamlit
- Pandas
- Plotly
- SQL
- SQLite
- PySpark
- CSV

## Project Modules

1. Data Ingestion – Reads cloud resource data.
2. Data Cleaning – Removes duplicates and validates data.
3. Cost Analysis – Calculates cloud expenditure.
4. Data Warehouse – Stores structured analytical data.
5. PySpark Analysis – Performs large-scale resource analysis.
6. AI Recommendation Engine – Generates rule-based optimization suggestions.
7. Dashboard – Displays analytics and recommendations.

## Key Features
- Total cloud cost analysis.
- Environment-wise cost visualization.
- Region-wise cost distribution.
- Resource-wise cost comparison.
- CPU and memory utilization analysis.
- Idle resource identification.
- Monthly and yearly savings estimation.
- Downloadable CSV reports.

## Sample Results

| Metric | Result |
|---|---:|
| Total Resources | 12 |
| Monthly Cloud Cost | $693.20 |
| Idle Candidates | 6 |
| Potential Monthly Savings | $262.80 |
| Potential Yearly Savings | $3,153.60 |

## How to Run Locally

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the dashboard:

```bash
python -m streamlit run dashboard/app.py
```

## Dataset
The project currently uses simulated AWS EC2 resource data for demonstration. It does not connect to live AWS accounts or generate actual AWS billing information.

## Future Scope
- Integration with live AWS billing data.
- Support for Microsoft Azure and Google Cloud.
- Machine learning-based cost forecasting.
- Automated anomaly detection.
- Advanced cloud optimization recommendations.

## Disclaimer
All savings figures are estimates based on simulated resource data. Recommendations must be reviewed before making changes to real cloud infrastructure.

## Author
CloudOpt – B.Tech Information Technology Project