# Customer Shopping Behavior Analysis

An end-to-end data analytics project exploring customer purchasing
patterns, product preferences, subscription behavior, and revenue trends
using **Python, SQL, and Power BI**.

## Project Overview

This project analyzes a dataset containing **3,900 purchase records and
18 columns**. The objective is to turn raw customer-shopping data into
useful business insights that can support decisions around customer
retention, subscriptions, product positioning, discounts, and marketing.

## Dashboard Preview

![Customer Behavior Analysis Dashboard](dashboard-preview.webp)

The interactive Power BI dashboard includes: - KPI cards for average
purchase amount, average review rating, and total customers. -
Subscription-status breakdown. - Revenue and customer distribution by
product category. - Revenue and customer distribution by age group. -
Slicers for subscription status, gender, category, and shipping type.

## Tools & Technologies

  -----------------------------------------------------------------------
  Tool                                Purpose
  ----------------------------------- -----------------------------------
  Python                              Data preparation, cleaning,
                                      exploratory analysis, and feature
                                      engineering

  Pandas                              Data manipulation and missing-value
                                      treatment

  MySQL                               Storing cleaned data and performing
                                      business analysis with SQL

  Power BI                            Interactive dashboard and data
                                      visualization
  -----------------------------------------------------------------------

## Dataset

-   **Records:** 3,900
-   **Columns:** 18
-   **Missing values:** 37 in `review_rating` before treatment

The dataset includes: - **Customer details:** age, gender, location,
subscription status. - **Purchase details:** item purchased, category,
purchase amount, season, size, and color. - **Shopping behavior:**
discount applied, previous purchases, purchase frequency, review rating,
and shipping type.

## Project Workflow

### 1. Data Cleaning & Exploration --- Python

-   Loaded the dataset using Pandas.
-   Inspected data types, structure, and summary statistics using
    `info()` and `describe()`.
-   Checked missing values and imputed missing `review_rating` values
    using the median rating within each product category.
-   Standardized column names to `snake_case`.
-   Created an `age_group` feature from customer age.
-   Created a `purchase_frequency_days` feature.
-   Checked the relationship between `discount_applied` and
    `promo_code_used`; removed the redundant `promo_code_used` column.
-   Loaded the cleaned DataFrame into the MySQL database for SQL
    analysis.

### 2. Business Analysis --- SQL

The SQL analysis addressed these business questions:

1.  **Revenue by Gender:** How does total revenue compare between male
    and female customers?
2.  **High-Spending Discount Users:** Which customers used discounts but
    still spent above the overall average purchase amount?
3.  **Top 5 Products by Rating:** Which products have the highest
    average review ratings?
4.  **Shipping Type Comparison:** How do average purchase amounts
    compare between Standard and Express shipping?
5.  **Subscribers vs. Non-Subscribers:** How do average spending and
    total revenue differ by subscription status?
6.  **Discount-Dependent Products:** Which five products have the
    highest percentage of discounted purchases?
7.  **Customer Segmentation:** How many customers fall into the New,
    Returning, and Loyal segments based on purchase history?
8.  **Top 3 Products per Category:** Which products are most frequently
    purchased within each category?
9.  **Repeat Buyers & Subscriptions:** Are customers with more than five
    previous purchases more likely to subscribe?
10. **Revenue by Age Group:** How much revenue does each age group
    contribute?

### 3. Dashboard Development --- Power BI

Built an interactive dashboard to make the analysis easier to explore.
Users can filter the report by subscription status, gender, category,
and shipping type, while comparing key purchase and customer metrics.

## Key Findings

The figures below are based on the analysis report and the dashboard:

-   **3,900** customer records are represented in the dataset.
-   **\$59.76** average purchase amount.
-   **3.75** average review rating.
-   Subscription status is approximately **27% Yes** and **73% No**.
-   Clothing contributes the highest revenue among the four displayed
    categories, followed by Accessories, Footwear, and Outerwear.
-   Clothing also has the highest customer count among the displayed
    categories.
-   The Middle Age group has the highest revenue and customer count in
    the dashboard.
-   In the SQL results, male customers generated higher total revenue
    than female customers in this dataset.
-   Average purchase amount was **\$60.48** for Express shipping and
    **\$58.46** for Standard shipping.
-   Subscribers had an average spend of **\$59.49**, compared with
    **\$59.87** for non-subscribers. Non-subscribers generated higher
    total revenue because the dataset contains more non-subscribers.

## Business Recommendations

Based on the analysis:

-   **Boost subscriptions:** Test exclusive benefits and offers to
    encourage non-subscribers to subscribe.
-   **Build customer loyalty:** Reward repeat buyers and encourage
    returning customers to become loyal customers.
-   **Review discount policy:** Evaluate discount performance while
    considering profit margins, not only purchase volume.
-   **Improve product positioning:** Feature highly rated and frequently
    purchased products in relevant campaigns.
-   **Use targeted marketing:** Tailor campaigns to age groups and
    customer segments; evaluate shipping preferences when planning
    promotions.

## Repository Structure

A suggested structure for organizing the project files:

``` text
customer-shopping-behavior-analysis/
│
├── data/
│   └── customer_shopping_behavior.csv
│
├── notebooks/
│   └── customer_behavior_analysis.ipynb
│
├── sql/
│   └── customer_behavior_analysis.sql
│
├── powerbi/
│   └── customer_behavior_dashboard.pbix
│
├── images/
│   └── dashboard-preview.webp
│
└── README.md
```

Adjust the filenames and folders to match the files you actually
publish.

## How to Reproduce the Analysis

1.  Clone or download this repository.

2.  Install Python and the required libraries:

    ``` bash
    pip install pandas sqlalchemy pymysql
    ```

3.  Place the source CSV in the project data folder.

4.  Run the Python cleaning and feature-engineering notebook/script.

5.  Create the MySQL database and load the cleaned data.

6.  Run the SQL queries from the `sql/` folder.

7.  Open the Power BI `.pbix` file and configure the MySQL connection
    for your environment.

> **Note:** Do not commit database passwords, private connection
> strings, or other credentials. Use your own local connection settings.

## Scope & Notes

-   This is an analysis of the supplied dataset, not a live retail
    system.
-   The dataset contains 3,900 records; findings describe this dataset
    and should not automatically be generalized to all customers or
    businesses.
-   The report describes the data as 3,900 purchases. Purchase records
    should not be interpreted as units sold because the dataset does not
    provide a quantity-sold field.
-   The dashboard presents descriptive comparisons. Differences between
    groups do not, by themselves, prove that one factor causes another.

## Author

**Aryan Khengare**\
Aspiring Data Analyst \| Python • SQL • Power BI

------------------------------------------------------------------------

*If you found this project useful, feel free to ⭐ the repository.*
