# SAFER-Research UK: AI-Powered Road Safety Risk Analysis

## 1. Project Overview

This research portfolio project explores how data analytics, machine learning, geospatial analysis, and explainable AI can support road safety research and evidence-based decision-making.

Inspired by the SAFER-AI (Safer Analytics For Enhanced Road Safety using AI) research project, this work aims to investigate road collision patterns, identify potential high-risk locations and periods, and develop interpretable analytical tools to communicate findings.

The project is intended as an independent research and learning initiative. It does not represent an official SAFER-AI system or policing tool.

## 2. Research Objectives

- Explore spatial and temporal patterns in road collisions across Great Britain.
- Identify collision hotspots and investigate how they vary over time.
- Examine associations between collision outcomes and recorded environmental, road, and traffic-related factors.
- Develop and evaluate machine learning models for collision-related prediction tasks.
- Apply explainable AI techniques to understand model predictions.
- Develop an interactive dashboard for communicating analytical findings.
- Investigate ethical, privacy, fairness, and responsible-AI considerations in road safety analytics.

## 3. Research Questions

1. How do collision patterns vary geographically and temporally across Great Britain?
2. Which locations exhibit consistently high collision counts, and how do these patterns change over time?
3. What factors are associated with collision severity in the available data?
4. Can machine learning models predict collision severity from recorded collision characteristics?
5. How can model predictions be explained and communicated transparently?
6. What are the limitations and ethical risks of using historical collision data to support road safety decisions?

## 4. Data Sources

The primary dataset is the UK Department for Transport's STATS19 road safety data.

The project will initially use:
- Collision records
- Vehicle records
- Casualty records
- The accompanying STATS19 data guide and documentation

Additional datasets, such as weather, road network, or traffic exposure data, may be incorporated where appropriate and available.

## 5. Planned Methodology

- Data acquisition and documentation
- Data quality assessment and cleaning
- Exploratory data analysis
- Geospatial and temporal analysis
- Feature engineering
- Baseline statistical modelling
- Machine learning model development and evaluation
- Explainability and model interpretation
- Interactive dashboard development
- Ethical assessment and research reporting

## 6. Technology Stack

- Python 3.12
- uv for Python environment and dependency management
- NumPy and Pandas
- SciPy and Statsmodels
- Matplotlib and Seaborn
- Scikit-learn
- GeoPandas and Shapely
- Folium and Plotly
- Streamlit
- Jupyter
- Git and GitHub

## 7. Responsible AI and Limitations

This project will distinguish collision counts, collision severity, and actual road safety risk.

Historical collision records alone cannot establish the probability of a collision without suitable exposure information, such as traffic volume or road usage.

The project will:
- Avoid treating historical collision patterns as proof of future risk.
- Report uncertainty, limitations, and potential bias.
- Consider privacy, fairness, transparency, and responsible use.
- Avoid presenting model outputs as grounds for individual suspicion or enforcement.
- Prioritise road safety insights and evidence-based prevention.

## 8. Project Status

**Current stage:** Environment setup and project organisation completed.

Next steps:
- Acquire and document the STATS19 dataset.
- Conduct initial data quality and exploratory analysis.
- Develop the first reproducible analytical workflow.

## 9. Disclaimer

This is an independent educational and research portfolio project inspired by road safety AI research. It is not an operational policing system, does not provide official risk assessments, and is not affiliated with the SAFER-AI project.