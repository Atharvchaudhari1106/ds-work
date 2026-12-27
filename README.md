# Data Science Work Repository (`ds-work`)

Welcome to your central Data Science repository! This workspace is configured for your Data Science coursework, practical sessions, assignments, and machine learning projects.

---

## 📁 Repository Structure

```text
ds-work/
├── .gitignore                                 # Ignores .venv, cache, and OS files
├── requirements.txt                           # Python project dependencies (pandas, numpy, scipy, matplotlib)
├── README.md                                  # Repository overview and setup guide
│
├── Intro to ds/                               # Intro to Data Science Foundation Track
│   ├── session_01_what_is_data_science.ipynb  # Session 1: What is Data Science? (All 4 tasks executed)
│   ├── session_02_data_science_lifecycle.ipynb# Session 2: Data Science Lifecycle (All 5 tasks executed)
│   ├── README.md                              # Complete course track documentation
│   └── data/                                  # Datasets (spotify_mini.csv, bookmyshow_movies.csv)
│
├── assignments/                               # Dedicated assignments directory
│   ├── README.md                              # Assignments index and submission guide
│   │
│   ├── git-branching-collaboration/           # Git Branching & Collaboration Module
│   │   ├── git_branching_collaboration.ipynb  # Execution & verification notebook
│   │   └── README.md                          # Full solutions documentation & merge logs
│   │
│   ├── publishing-projects-ds-portfolio/      # Publishing Projects & Building Your DS Portfolio
│   │   ├── publishing_projects_ds_portfolio.ipynb # Comprehensive execution & verification notebook
│   │   └── README.md                          # Full solutions documentation & GitHub links
│   │
│   ├── professional-project-structure/        # Professional Project Structure for DA/DS
│   │   ├── professional_project_structure.ipynb # Execution & verification notebook
│   │   └── README.md                          # Full solutions documentation & audit
│   │
│   ├── git-installation-fundamentals/         # Git Installation + Fundamentals Module
│   │   ├── git_installation_fundamentals.ipynb# Execution & verification notebook
│   │   └── README.md                          # Full solutions documentation & CLI logs
│   │
│   ├── git-github/                            # Git & GitHub Module
│   │   ├── git_github_assignment.ipynb        # Terminal execution & verification notebook
│   │   └── README.md                          # Full solutions documentation & GitHub links
│   │
│   ├── session-02-data-science-lifecycle/     # Session 2: Data Science Lifecycle
│   │   ├── session_02_data_science_lifecycle.ipynb # Primary interactive notebook (All 5 tasks solved & executed)
│   │   ├── README.md                          # Full solutions documentation
│   │   └── data/                              # Supporting datasets
│   │
│   ├── session-01-intro-to-statistics/        # Session 1: Introduction to Statistics in Data Science
│   │   ├── session_01_intro_to_statistics.ipynb # Primary interactive notebook (All 4 tasks solved & executed)
│   │   └── README.md                          # Session 1 task descriptions & answers
│   │
│   ├── session-02-mean-median-mode/           # Session 2: Mean, Median & Mode
│   │   ├── session_02_mean_median_mode.ipynb  # Primary interactive notebook (All 5 tasks solved & executed)
│   │   ├── playlist_stats.py                  # Task 1 Python script (explicitly requested)
│   │   ├── README.md                          # Session 2 task descriptions & answers
│   │   └── data/
│   │       └── ipl_player_runs.csv            # Real-world dataset for Task 5
│   │
│   ├── session-03-variance-and-standard-deviation/ # Session 3: Variance & Standard Deviation
│   │   ├── session_03_variance_and_standard_deviation.ipynb # Primary interactive notebook (All 4 tasks solved & executed)
│   │   └── README.md                          # Session 3 task descriptions & answers
│   │
│   ├── session-04-skewness-basic/             # Session 4: Skewness (Basic)
│   │   ├── session_04_skewness_basic.ipynb    # Primary interactive notebook (All 4 tasks solved & executed)
│   │   └── README.md                          # Session 4 task descriptions & answers
│   │
│   ├── session-05-sampling/                   # Session 5: Sampling
│   │   ├── session_05_sampling.ipynb          # Primary interactive notebook (All 5 tasks solved & executed)
│   │   └── README.md                          # Session 5 task descriptions & answers
│   │
│   ├── session-06-hypothesis-testing-basic/   # Session 6: Hypothesis Testing (Basic)
│   │   ├── session_06_hypothesis_testing_basic.ipynb # Primary interactive notebook (All 4 tasks solved & executed)
│   │   └── README.md                          # Session 6 task descriptions & answers
│   │
│   ├── session-07-correlation/                # Session 7: Correlation
│   │   ├── session_07_correlation.ipynb       # Primary interactive notebook (All 4 tasks solved & executed)
│   │   └── README.md                          # Session 7 task descriptions & answers
│   │
│   ├── session-08-probability-basics/         # Session 8: Probability Basics
│   │   ├── session_08_probability_basics.ipynb # Primary interactive notebook (All 5 tasks solved & executed)
│   │   └── README.md                          # Session 8 task descriptions & answers
│   │
│   ├── session-09-normal-distribution/        # Session 9: Normal Distribution
│   │   ├── session_09_normal_distribution.ipynb # Primary interactive notebook (All 4 tasks solved & executed)
│   │   └── README.md                          # Session 9 task descriptions & answers
│   │
│   ├── session-10-bayes-theorem-basic/        # Session 10: Bayes' Theorem (Basic)
│   │   ├── session_10_bayes_theorem_basic.ipynb # Primary interactive notebook (All 4 tasks solved & executed)
│   │   └── README.md                          # Session 10 task descriptions & answers
│   │
│   ├── session-11-vectors-and-matrices-basic/ # Session 11: Vectors & Matrices (Basic)
│   │   ├── session_11_vectors_and_matrices_basic.ipynb # Primary interactive notebook (All 4 tasks solved & executed)
│   │   └── README.md                          # Session 11 task descriptions & answers
│   └── session-12-matrix-multiplication-linear-regression/ # Session 12: Matrix Multiplication & Linear Regression
│       ├── session_12_matrix_multiplication_linear_regression.ipynb # Primary interactive notebook (All 5 tasks solved & executed)
│       └── README.md                          # Session 12 task descriptions & answers
│
├── assignment-2/                              # Dedicated SQL & Database Coursework Track
│   ├── README.md                              # Track 2 overview and session index
│   ├── session-01-database-intro-and-sql-basics/ # Session 1: Database Introduction & SQL Basics
│   │   ├── session_01_database_intro_sql_basics.ipynb # Executed interactive notebook
│   │   ├── solution.sql                       # Complete SQL script (MySQL & PostgreSQL compatible)
│   │   ├── setup_and_verify.py                # Automated test & verification script
│   │   └── README.md                          # Comprehensive session walkthrough & AI answers
│   │
│   ├── session-02-database-setup-and-create-table/ # Session 2: Database Setup + CREATE TABLE
│   │   ├── session_02_database_setup_and_create_table.ipynb # Executed interactive notebook
│   │   ├── solution.sql                       # Complete SQL script (restaurants & users schemas)
│   │   ├── setup_and_verify.py                # Automated test & verification script
│   │   └── README.md                          # Comprehensive session walkthrough & error guide
│   │
│   ├── session-03-insert-update-and-delete/   # Session 3: INSERT, UPDATE & DELETE
│   │   ├── session_03_insert_update_and_delete.ipynb # Executed interactive notebook
│   │   ├── solution.sql                       # Complete SQL script (DML operations & string concats)
│   │   ├── setup_and_verify.py                # Automated test & verification script
│   │   └── README.md                          # Comprehensive session walkthrough & safety guide
│   │
│   ├── session-04-select-statement-basics/    # Session 4: SELECT Statement Basics
│   │   ├── session_04_select_statement_basics.ipynb # Executed interactive notebook
│   │   ├── solution.sql                       # Complete SQL script (LIMIT, DISTINCT, Aliases)
│   │   ├── setup_and_verify.py                # Automated test & verification script
│   │   └── README.md                          # Comprehensive session walkthrough & debugging guide
│   │
│   ├── session-05-where-clause-and-like/      # Session 5: WHERE Clause + LIKE Operator
│   │   ├── session_05_where_clause_and_like.ipynb # Executed interactive notebook
│   │   ├── solution.sql                       # Complete SQL script (LIKE, BETWEEN, IN)
│   │   ├── setup_and_verify.py                # Automated test & verification script
│   │   └── README.md                          # Comprehensive session walkthrough & operator guide
│   │
│   ├── session-06-order-by-and-sorting/       # Session 6: ORDER BY + Sorting
│   │   ├── session_06_order_by_and_sorting.ipynb # Executed interactive notebook
│   │   ├── solution.sql                       # Complete SQL script (ASC, DESC, Multi-Column)
│   │   ├── setup_and_verify.py                # Automated test & verification script
│   │   └── README.md                          # Comprehensive session walkthrough & sorting guide
│   │
│   ├── session-07-aggregate-functions/        # Session 7: Aggregate Functions
│   │   ├── session_07_aggregate_functions.ipynb # Executed interactive notebook
│   │   ├── tiffin_aggregates.sql              # Deliverable SQL script (COUNT, SUM, AVG, MIN, MAX, COALESCE)
│   │   ├── solution.sql                       # Complete SQL script (DDL, seed data, UPDATE, aggregates)
│   │   ├── setup_and_verify.py                # Automated test & verification script
│   │   └── README.md                          # Comprehensive session walkthrough & NULL-handling guide
│   │
│   ├── session-08-group-by-and-having/        # Session 8: GROUP BY + HAVING
│   │   ├── session_08_group_by_and_having.ipynb # Executed interactive notebook
│   │   ├── solution.sql                       # Complete SQL script (GROUP BY, HAVING, Aggregations)
│   │   ├── setup_and_verify.py                # Automated test & verification script
│   │   └── README.md                          # Comprehensive session walkthrough & aggregation guide
│   │
│   ├── session-09-joins-part-1/               # Session 9: JOINS - Part 1
│   │   ├── session_09_joins_part_1.ipynb      # Executed interactive notebook (INNER, LEFT, RIGHT JOIN)
│   │   ├── solution.sql                       # Complete SQL script (Restaurants & Dishes, Spotify scenario)
│   │   ├── setup_and_verify.py                # Automated test & verification script
│   │   └── README.md                          # Comprehensive session walkthrough & join semantics guide
│   │
│   ├── session-10-joins-part-2/               # Session 10: JOINS - Part 2
│   │   ├── session_10_joins_part_2.ipynb      # Executed interactive notebook (FULL, SELF, Multi-Table JOINs)
│   │   ├── solution.sql                       # Complete SQL script (Influencers, Playlists, Users/Orders/Payments)
│   │   ├── setup_and_verify.py                # Automated test & verification script
│   │   └── README.md                          # Comprehensive session walkthrough & advanced join guide
│   │
│   ├── session-11-subqueries/                 # Session 11: Subqueries
│   │   ├── session_11_subqueries.ipynb        # Executed interactive notebook (WHERE, SELECT, IN, Division)
│   │   ├── solution.sql                       # Complete SQL script (Restaurants, Users, Movies, Sellers)
│   │   ├── setup_and_verify.py                # Automated test & verification script
│   │   └── README.md                          # Comprehensive session walkthrough & subqueries guide
│   │
│   ├── session-12-cte-with-clause/            # Session 12: CTE (WITH Clause)
│   │   ├── session_12_cte_with_clause.ipynb   # Executed interactive notebook (CTEs, Recursive, Refactoring)
│   │   ├── solution.sql                       # Complete SQL script (Products, Ahmedabad, Instagram, BookMyShow)
│   │   ├── setup_and_verify.py                # Automated test & verification script
│   │   └── README.md                          # Comprehensive session walkthrough & CTE reference
│   │
│   ├── session-13-window-functions-part-1/    # Session 13: Window Functions - Part 1
│   │   ├── session_13_window_functions_part_1.ipynb # Executed interactive notebook (ROW_NUMBER, RANK, DENSE_RANK)
│   │   ├── solution.sql                       # Complete SQL script (Playlists, OVER, PARTITION BY, Top 2 Playlists)
│   │   ├── setup_and_verify.py                # Automated test & verification script
│   │   └── README.md                          # Comprehensive session walkthrough & ranking guide
│   │
│   ├── session-14-window-functions-part-2/    # Session 14: Window Functions - Part 2
│   │   ├── session_14_window_functions_part_2.ipynb # Executed interactive notebook (LAG, LEAD, Running Total, Moving Avg)
│   │   ├── solution.sql                       # Complete SQL script (LAG, LEAD, Running Total, Moving Avg)
│   │   ├── setup_and_verify.py                # Automated test & verification script
│   │   └── README.md                          # Comprehensive session walkthrough & window frames guide
│   │
│   ├── session-15-sql-python-integration/    # Session 15: SQL + Python Integration
│   │   ├── session_15_sql_python_integration.ipynb # Executed interactive notebook (Tasks 1-5)
│   │   ├── solution.sql                       # Complete SQL script (DDL, DML, Queries)
│   │   ├── daily_summary.py                   # Automated standalone pipeline script for Task 5
│   │   ├── setup_and_verify.py                # Automated test & verification script
│   │   └── README.md                          # Comprehensive session walkthrough & Python sqlite3 guide
│   │
│   ├── session-16-sql-project-sales-analysis/ # Session 16: SQL Project - Sales Analysis
│   │   ├── session_16_sql_project_sales_analysis.ipynb # Executed interactive notebook (Tasks 1-5)
│   │   ├── solution.sql                       # Complete SQL script (FoodOrders, TopSongs, KPIs)
│   │   ├── setup_and_verify.py                # Automated test & verification script
│   │   ├── food_orders.csv                    # Food delivery orders raw dataset
│   │   └── README.md                          # Comprehensive session walkthrough & sales analytics guide
│   │
│   ├── session-17-sql-project-hr-analysis/    # Session 17: SQL Project - HR Analysis
│   │   ├── session_17_sql_project_hr_analysis.ipynb # Executed interactive notebook (Tasks 1-5)
│   │   ├── solution.sql                       # Complete SQL script (Restaurant, Review, Joins, Window)
│   │   ├── setup_and_verify.py                # Automated test & verification script
│   │   └── README.md                          # Comprehensive session walkthrough & review analytics guide
│   │
│   ├── session-18-interview-questions-final-revision/ # Session 18: Interview Questions + Final Revision
│   │   ├── session_18_interview_questions_final_revision.ipynb # Executed interactive notebook (Tasks 1-5)
│   │   ├── solution.sql                       # Complete SQL script (Aggregation, Joins, Subqueries, Windows, Indexing)
│   │   ├── setup_and_verify.py                # Automated test & verification script
│   │   └── README.md                          # Comprehensive session walkthrough & interview revision guide
│   │
│   └── case-study-zomato-bangalore-restaurants/ # Case Study: Zomato Bangalore Restaurants
│       ├── case_study_zomato_bangalore_restaurants.ipynb # Executed interactive notebook (Tasks 1-5)
│       ├── solution.sql                       # Complete SQL script (Koramangala, Pricing, Low-Rating, Segments, Chains)
│       ├── setup_and_verify.py                # Automated test & verification script
│       ├── zomato_bangalore.csv               # Comprehensive Bangalore restaurants dataset
│       └── README.md                          # Complete case study report & strategic recommendations
│
├── Data collection, Cleaning, Visualization and Analysis/ # Comprehensive 15-Session Data Wrangling & EDA Track
│   ├── README.md                              # Detailed module curriculum & 15-session syllabus
│   ├── Session-01/ to Session-03/             # NumPy Foundations, Indexing, Matrix Operations
│   ├── Session-04/ to Session-05/             # Data Collection using Pandas (Parts 1 & 2)
│   ├── Session-06/ to Session-08/             # Data Cleaning: Missing Values, Outliers, Duplicates & Typos
│   ├── Session-09/                            # Working with Date & Time Data
│   ├── Session-10/ to Session-11/             # Data Visualization with Matplotlib (Parts 1 & 2)
│   ├── Session-12/ to Session-13/             # Data Visualization with Seaborn (Parts 1 & 2)
│   └── Session-14/ to Session-15/             # Exploratory Data Analysis (EDA) & Auto-EDA Case Studies
│
├── assignment-3/                              # Dedicated NumPy & Numerical Computing Track
│   ├── README.md                              # Track 3 overview and session index
│   ├── kirana_numpy.ipynb                     # Quick-access copy of Session 1 notebook
│   ├── kirana_numpy.py                        # Quick-access copy of Session 1 Python runner
│   ├── kirana_indexing.ipynb                  # Quick-access copy of Session 2 notebook
│   ├── kirana_indexing.py                     # Quick-access copy of Session 2 Python runner
│   ├── kirana_matrix.ipynb                    # Quick-access copy of Session 3 notebook
│   ├── kirana_matrix.py                       # Quick-access copy of Session 3 Python runner
│   ├── society_collect.ipynb                  # Quick-access copy of Session 4 notebook
│   ├── society_collect.py                     # Quick-access copy of Session 4 Python runner
│   ├── fest_collect.ipynb                     # Quick-access copy of Session 5 notebook
│   ├── fest_collect.py                        # Quick-access copy of Session 5 Python runner
│   │
│   ├── s01_kirana_numpy/                      # Session 1: NumPy Foundations (Part 1: Arrays & Creation)
│   │   ├── kirana_numpy.ipynb                 # Primary executed interactive notebook (Tasks 1-4)
│   │   ├── kirana_numpy.py                    # Zero-dependency Python verification script
│   │   └── README.md                          # Comprehensive session walkthrough & array audit report
│   │
│   ├── s02_kirana_indexing/                   # Session 2: NumPy Intermediate (Part 2: Indexing, Slicing, Broadcasting)
│   │   ├── kirana_indexing.ipynb              # Primary executed interactive notebook (Tasks 1-4)
│   │   ├── kirana_indexing.py                 # Zero-dependency Python verification script
│   │   └── README.md                          # Comprehensive session walkthrough & broadcasting guide
│   │
│   ├── s03_kirana_matrix/                     # Session 3: NumPy Advanced (Part 3: Matrix Ops & Manipulation)
│   │   ├── kirana_matrix.ipynb                # Primary executed interactive notebook (Tasks 1-4)
│   │   ├── kirana_matrix.py                   # Zero-dependency Python verification script
│   │   └── README.md                          # Comprehensive session walkthrough & linear algebra guide
│   │
│   ├── s04_society_collect/                   # Session 4: Data Collection using Pandas (Part 1)
│   │   ├── society_collect.ipynb              # Primary executed interactive notebook (Tasks 1-4)
│   │   ├── society_collect.py                 # Zero-dependency Python verification script
│   │   ├── readings_comma.csv                 # Standard CSV export (1,200 rows)
│   │   ├── readings_semicolon.csv             # Semicolon-delimited CSV export
│   │   ├── readings_tab.tsv                   # Tab-separated values export
│   │   ├── readings.xlsx                      # Excel workbook export (openpyxl)
│   │   ├── readings.json                      # JSON records export
│   │   ├── meter_big.csv                      # 60,000-row smart meter dataset for chunking
│   │   ├── readings_messy.csv                 # Injected data defects dataset
│   │   ├── society_issue_report.csv           # Columnar diagnostic issue report
│   │   └── README.md                          # Comprehensive session walkthrough & data ingestion guide
│   │
│   └── s05_fest_collect/                      # Session 5: Data Collection using Pandas (Part 2)
│       ├── fest_collect.ipynb                 # Primary executed interactive notebook (Tasks 1-4)
│       ├── fest_collect.py                    # Zero-dependency Python verification script
│       ├── fest.db                            # SQLite database with registrations table
│       ├── sponsors_api.json                  # Nested API-style JSON payload (15 sponsors)
│       ├── fest_events.csv                    # Event master catalog with venue and budget
│       ├── fest_master.csv                    # Master merged dataset (400 rows x 9 columns)
│       ├── fest_data/                         # Partitioned batch CSV files
│       └── README.md                          # Comprehensive session walkthrough & multi-source guide
│
├── assignment-4/                              # Dedicated DSA (Data Structures & Algorithms) Track
│   ├── README.md                              # DSA overview and 30-session index
│   ├── Session-01/ to Session-30/             # Complete DSA sessions, labs, problems & mini-project
│   └── assessment/                            # DSA Assessment (Sections A–D)
│
├── assignment-5/                              # Machine Learning Foundations Track
│   ├── README.md                              # Assignment 5 overview and session index
│   ├── Session-01/                            # Introduction to Machine Learning (no scikit-learn)
│   │   ├── ml_intro_fest.ipynb                # Executed notebook (Tasks 1–4)
│   │   ├── fest_registrations.csv             # 300-row college-fest dataset
│   │   ├── fest_pipeline.py                   # Modular ML pipeline (ThresholdModel)
│   │   ├── fest_model.json                    # Saved best model parameters
│   │   ├── predict_attendance.py              # CLI inference for 3 sample students
│   │   └── README.md                          # Session 1 summary and results
│   ├── Session-02/                            # Core ML Concepts (Bias-Variance Tradeoff)
│   │   ├── core_ml_concepts.ipynb             # Executed notebook (Tasks 1–4)
│   │   ├── degree_rmse.csv                    # Degree 1–10 train & validation RMSE table
│   │   ├── bias_variance_curve.png            # Bias-variance tradeoff plot
│   │   ├── overfit_check.csv                  # One-time test check (degrees 1, 2, 10)
│   │   └── README.md                          # Session 2 summary and results
│   ├── Session-03/                            # Data Preprocessing Part 1 (Missing Values & Encoding)
│   │   ├── bike_preprocessing.ipynb           # Executed notebook (Tasks 1–4)
│   │   ├── bike_listings_raw.csv              # Raw 400-row dataset with outliers & NaNs
│   │   ├── bike_encoded_train.csv             # Imputed + encoded training split
│   │   ├── bike_prep_train.csv                # ColumnTransformer train output (0 NaNs)
│   │   ├── bike_prep_test.csv                 # ColumnTransformer test output (0 NaNs)
│   │   └── README.md                          # Session 3 summary and results
│   ├── Session-04/                            # Data Preprocessing Part 2 (Scaling, Selection, Outliers)
│   │   ├── bike_scaling_selection.ipynb       # Executed notebook (Tasks 1–4)
│   │   ├── bike_capped_train.csv              # IQR-capped training split
│   │   ├── bike_capped_test.csv               # IQR-capped test split
│   │   ├── scaling_compare.png                # 2×3 histogram comparison grid
│   │   ├── selected_features.csv              # 3-method feature selection table
│   │   ├── bike_ready_train.csv               # Final 5-feature train matrix
│   │   ├── bike_ready_test.csv                # Final 5-feature test matrix
│   │   ├── bike_prep_pipeline.joblib          # Serialized StandardScaler + RFE pipeline
│   │   └── README.md                          # Session 4 summary and results
│   ├── Session-05/                            # Regression Algorithms Part 1 (Foundations)
│   │   ├── society_regression.ipynb           # Executed notebook (Tasks 1–4)
│   │   ├── society_units.csv                  # 300-row housing society dataset
│   │   ├── area_vs_units.png                  # Scatter + OLS regression line plot
│   │   ├── cost_curve.png                     # Manual MSE cost vs slope curve
│   │   └── README.md                          # Session 5 summary and results
│   ├── Session-06/                            # Regression Algorithms Part 2 (Multiple Linear Regression)
│   │   ├── society_multi_regression.ipynb     # Executed notebook (Tasks 1–4)
│   │   ├── coef_table.csv                     # Full model coefficients & interpretations
│   │   ├── matrix_vs_sklearn.csv              # Normal equation vs sklearn verification
│   │   ├── vif_before_after.csv               # VIF & NumPy MSE before/after drop
│   │   ├── feature_ranking.png                # Absolute standardized coefficients bar chart
│   │   ├── society_multi_model.joblib         # Saved reduced standardized model
│   │   └── README.md                          # Session 6 summary and results
│   ├── Session-07/                            # Regression Model Evaluation
│   │   ├── regression_evaluation.ipynb        # Executed notebook (Tasks 1–4)
│   │   ├── regression_metrics.csv             # Simple vs Multiple MSE, RMSE, MAE, R²
│   │   ├── residual_plots.png                 # 2×2 residual diagnostic grid
│   │   ├── error_bands.csv                    # Absolute error bands & relative RMSE
│   │   ├── overfit_detection.csv              # Clean vs 30-noise-column overfitting check
│   │   └── README.md                          # Session 7 summary and results
│   ├── Session-08/                            # Regression Algorithms Part 3 (Polynomial Regression)
│   │   ├── mpg_polynomial.ipynb               # Executed notebook (Tasks 1–4)
│   │   ├── mpg_linear_fit.png                 # Straight-line fit on mpg vs horsepower
│   │   ├── mpg_curves.png                     # Linear, quadratic & cubic curves
│   │   ├── degree_scores.csv                  # Degree 1–10 train & test RMSE
│   │   ├── degree_curve.png                   # Degree vs RMSE curve
│   │   ├── coef_growth.csv                    # Max |coef_| for degrees 1–10
│   │   ├── coef_growth.png                    # Log-scale coefficient growth chart
│   │   └── README.md                          # Session 8 summary and results
│   ├── Session-09/                            # Regularization Techniques Part 1 (L1 & L2)
│   │   ├── mpg_regularization.ipynb           # Executed notebook (Tasks 1–4)
│   │   ├── regularization_compare.csv         # Linear vs Ridge vs Lasso vs ElasticNet
│   │   ├── coef_shrinkage.png                 # Sorted |coef_| + 1e-6 log-scale plot
│   │   ├── lasso_alpha_sweep.png              # 2-panel Lasso alpha sweep
│   │   ├── mpg_lasso.joblib                   # Saved best Lasso model
│   │   └── README.md                          # Session 9 summary and results
│   ├── Session-10/                            # Classification Part 1 (Logistic Regression)
│   │   ├── coaching_logistic.ipynb            # Executed notebook (Tasks 1–4)
│   │   ├── coaching_results.csv               # 400-row coaching class dataset
│   │   ├── odds_table.csv                     # Log-odds coefficients & odds ratios
│   │   ├── sigmoid_curve.png                  # S-curve with 0.3, 0.5, 0.7 thresholds
│   │   ├── band_model.joblib                  # Saved 3-class result_band model
│   │   └── README.md                          # Session 10 summary and results
│   ├── Session-11/                            # Classification Part 2 (KNN + Naive Bayes)
│   │   ├── knn_nb_digits.ipynb                # Executed notebook (Tasks 1–4)
│   │   ├── knn_errors.png                     # 10 misclassified handwritten digits
│   │   ├── k_vs_accuracy.png                  # Euclidean vs Manhattan validation curves
│   │   ├── digit_model_compare.csv            # NB vs Best KNN accuracy & timing
│   │   └── README.md                          # Session 11 summary and results
│   ├── Session-12/                            # Classification Part 3 (Decision Trees)
│   │   ├── penguin_tree.ipynb                 # Executed notebook (Tasks 1–4)
│   │   ├── penguin_tree.png                   # Depth-3 decision tree diagram
│   │   ├── gini_vs_entropy.csv                # 12-tree criterion & depth comparison
│   │   ├── gini_vs_entropy.png                # Gini vs Entropy test accuracy plot
│   │   ├── tree_importance.png                # Pruned tree feature importances
│   │   ├── penguin_tree.joblib                # Saved pruned decision tree model
│   │   └── README.md                          # Session 12 summary and results
│   ├── Session-13/                            # Classification Part 4 (Random Forest)
│   │   ├── tiffin_forest.ipynb                # Executed notebook (Tasks 1–4)
│   │   ├── tiffin_orders.csv                  # 3,000-row Ahmedabad tiffin dataset
│   │   ├── tree_vs_forest.csv                 # Single tree vs 100-tree forest
│   │   ├── forest_tuning.csv                  # 16-combo OOB & test accuracy grid
│   │   ├── forest_heatmap.png                 # Test accuracy heatmap
│   │   ├── tiffin_importance.png              # Best OOB forest feature importances
│   │   ├── tiffin_late_rf.joblib              # Saved best OOB Random Forest model
│   │   └── README.md                          # Session 13 summary and results
│   ├── Session-14/                            # Classification Part 5 (Support Vector Machines)
│   │   ├── svm_kernels.ipynb                  # Executed notebook (Tasks 1–4)
│   │   ├── svm_scaling.csv                    # Raw vs StandardScaler linear SVC
│   │   ├── kernel_compare.csv                 # linear vs rbf vs poly comparison
│   │   ├── kernel_boundaries.png              # 2D DecisionBoundaryDisplay comparison
│   │   ├── svm_grid.csv                       # Manual 9-pair RBF tuning (no GridSearchCV)
│   │   └── README.md                          # Session 14 summary and results
│   ├── Session-15/                            # Classification Part 6 (Boosting)
│   │   ├── titanic_boosting.ipynb             # Executed notebook (Tasks 1–4)
│   │   ├── titanic_ready.csv                  # Prepared 891-row Titanic dataset
│   │   ├── adaboost_vs_stump.csv              # Stump vs AdaBoost comparison
│   │   ├── gb_staged_accuracy.png             # 200-stage Gradient Boosting curve
│   │   ├── boosting_compare.csv               # Tree vs RF vs AdaBoost vs GB
│   │   ├── titanic_boost.joblib               # Saved best boosting model
│   │   └── README.md                          # Session 15 summary and results
│   ├── Session-16/                            # Classification Metrics Part 1 (UPI Fraud)
│   │   ├── upi_fraud_metrics.ipynb            # Executed notebook (Tasks 1–4)
│   │   ├── upi_fraud.csv                      # 6,000-row UPI fraud dataset (6.27% fraud)
│   │   ├── upi_confusion.png                  # Side-by-side TN/FP/FN/TP heatmaps
│   │   ├── fraud_metrics.csv                  # Verified manual vs sklearn metrics
│   │   └── README.md                          # Session 16 summary and results
│   ├── Session-17/                            # Classification Metrics Part 2 (ROC / PR / Log Loss)
│   │   ├── upi_fraud_curves.ipynb             # Executed notebook (Tasks 1–4)
│   │   ├── fraud_roc.png                      # ROC curves with AUC + diagonal baseline
│   │   ├── fraud_pr.png                       # PR curves with AP + no-skill baseline
│   │   ├── fraud_eval_summary.csv             # Dummy vs LR vs RF + best_for column
│   │   └── README.md                          # Session 17 summary and results
│   ├── Session-18/                            # Model Evaluation Part 1 (Cross Validation)
│   │   ├── recharge_cv.ipynb                  # Executed notebook (Tasks 1–4)
│   │   ├── recharge_churn.csv                 # 4,000-row recharge churn dataset
│   │   ├── holdout_f1.csv                     # Test F1 across seeds 0..4 + min/max/std
│   │   ├── kfold_vs_stratified.csv            # KFold vs StratifiedKFold on sorted data
│   │   ├── best_fold_choice.csv               # 3 vs 5 vs 10 fold CV selection
│   │   └── README.md                          # Session 18 summary and results
│   ├── Session-19/                            # Model Evaluation Part 2 (Hyperparameter Tuning)
│   │   ├── recharge_tuning.ipynb              # Executed notebook (Tasks 1–4 + chart)
│   │   ├── recharge_churn.csv                 # 4,000-row recharge churn dataset
│   │   ├── svm_grid_results.csv               # SVM Pipeline GridSearchCV results
│   │   ├── imbalance_compare.csv              # As-is vs class_weight vs SMOTE metrics
│   │   ├── tuning_gap.csv                     # Train vs CV vs Test F1 generalization gap
│   │   ├── churn_final.joblib                 # Saved best-generalizing pipeline (SVM)
│   │   ├── tuning_comparison.png              # Imbalance & generalization-gap chart
│   │   └── README.md                          # Session 19 summary and results
│   ├── Session-20/                            # Time Series Analysis - Intro
│   │   ├── flights_timeseries.ipynb           # Executed notebook (Tasks 1–4 + charts)
│   │   ├── flights.csv                        # 144-month airline passengers dataset
│   │   ├── flights_decomposition.png          # 5-row multiplicative decomposition + YoY %
│   │   ├── flights_quarterly.csv              # Quarterly totals via resample('QS').sum()
│   │   ├── flights_smoothing.png              # Rolling mean (12m) vs EWM (span=12)
│   │   ├── adf_results.csv                    # ADF stationarity tests across 4 versions
│   │   ├── arima_compare.csv                  # AR(2), MA(2), ARMA(1,1), ARIMA(1,1,1) RMSE
│   │   ├── flights_forecasts.png              # 24-month forecast comparison vs actuals
│   │   └── README.md                          # Session 20 summary and results
│   ├── Session-21/                            # Time Series (ML Forecasting for a Kirana Store)
│   │   ├── kirana_forecast.ipynb              # Executed notebook (Tasks 1–4 + chart)
│   │   ├── kirana_features.csv                # 731 daily rows + leak-free lag/rolling features
│   │   ├── rf_predictions.csv                 # 90-day test forecasts (naive, RF, XGBoost)
│   │   ├── kirana_forecast.png                # 90-day actual vs 3 forecasts plot
│   │   ├── kirana_forecast_metrics.csv        # Custom NumPy MAE, RMSE, MAPE, SMAPE
│   │   └── README.md                          # Session 21 summary and results
│   └── Session-22/                            # End-to-End Case Study: NBFC Loan Default
│       ├── nbfc_loan_case_study.ipynb         # Executed notebook (Tasks 1–4 + ROC chart)
│       ├── nbfc_loans_raw.csv                 # 5,000-row raw NBFC dataset (missing + outliers)
│       ├── nbfc_train_test.npz                # Leak-free preprocessed train/test arrays
│       ├── nbfc_roc.png                       # ROC curves with ROC-AUC (LR vs RF)
│       ├── top_risk_factors.csv               # Top 5 Random Forest feature importances
│       ├── nbfc_final_model.joblib            # Saved best model (LogisticRegression)
│       └── README.md                          # Session 22 summary and results
│
├── notebooks/                                 # General exploratory data analysis (EDA)
├── data/                                      # Shared raw and processed datasets
│
├── sql-assessment/                            # TOPS Technologies Data Science Assessment M4-A1 (Modules 3-4)
├── food-delivery-pipeline/                    # Food Delivery Demand Pipeline Assessment M2-A1
├── my-movie-ratings/                          # Movie Ratings Analysis & Data Science Portfolio Project
├── foodie-favorites/                          # Foodie Favorites & Music Recommendation Project
├── python-module-6/                           # Advanced Python Programming, REST APIs & Case Studies
├── music-app/                                 # Fullstack Music Player & Interactive Web Application
└── Zomato-Cleaning-and-Visualization/         # Zomato Restaurant Dataset Cleaning & Spatial EDA
```

---

## 🚀 Projects & Module Portfolios

| Folder | Topic / Focus | Core Technologies |
| :--- | :--- | :--- |
| [`assignments/`](./assignments/) | Assignment Track 1: Statistics & Git Coursework | Jupyter, SciPy, NumPy, Matplotlib, Git |
| [`assignment-2/`](./assignment-2/) | Assignment Track 2: Working with Databases & SQL | SQL (MySQL, PostgreSQL, SQLite), Pandas |
| [`Data collection, Cleaning, Visualization and Analysis/`](./Data%20collection,%20Cleaning,%20Visualization%20and%20Analysis/) | 15-Session Data Collection, Cleaning, Visualization & EDA Track | NumPy, Pandas, Matplotlib, Seaborn, YData Profiling, Missingno |
| [`assignment-3/`](./assignment-3/) | Assignment Track 3: NumPy Foundations & Data Science | NumPy, Vectorization, Memory Layout, Python 3 |
| [`assignment-4/`](./assignment-4/) | Assignment Track 4: Data Structures & Algorithms (DSA) | Python 3, Algorithms, Data Structures |
| [`assignment-5/`](./assignment-5/) | Assignment Track 5: Machine Learning Foundations | NumPy, Pandas, Matplotlib, Scikit-learn |
| [`sql-assessment/`](./sql-assessment/) | TOPS Technologies Data Science M4-A1 Assessment | SQLite, Pandas, NumPy, Matplotlib, Seaborn |
| [`food-delivery-pipeline/`](./food-delivery-pipeline/) | Food Delivery Demand & Pipeline M2-A1 Assessment | Python, Git Flow, OOP, Functional Tools |
| [`my-movie-ratings/`](./my-movie-ratings/) | Movie Ratings Analysis & Portfolio Page | Jupyter Notebook, Pandas, Data Viz, Git LFS |
| [`foodie-favorites/`](./foodie-favorites/) | Foodie Favorites & Curated Playlists | Markdown, Data Aggregation |
| [`python-module-6/`](./python-module-6/) | Core & Advanced Python, REST APIs, Crypto Tracker | Python 3, `requests`, `requests.Session()` |
| [`music-app/`](./music-app/) | Interactive Music Application & Server | Node.js, Vite, JavaScript, HTML5/CSS3 |
| [`Zomato-Cleaning-and-Visualization/`](./Zomato-Cleaning-and-Visualization/) | Zomato Dataset Cleaning & Spatial Mapping | Pandas, Seaborn, Folium / Geopandas |


---

## 🛠️ Environment Setup

A dedicated Python virtual environment `.venv` is configured with `pandas`, `numpy`, `scipy`, and `matplotlib`.

### Activate the environment:
**Windows PowerShell:**
```powershell
.\.venv\Scripts\Activate.ps1
```

**Windows Command Prompt (cmd):**
```cmd
.venv\Scripts\activate.bat
```

To install any future libraries:
```powershell
.venv\Scripts\pip install <package_name>
.venv\Scripts\pip freeze > requirements.txt
```

---

## 📤 Pushing Changes to GitHub

```powershell
git add .
git commit -m "feat: complete Sessions 1 through 9 executed notebooks"
git push origin main
```
