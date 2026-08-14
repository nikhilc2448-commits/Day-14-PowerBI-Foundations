# Day 14 – Power BI Foundations

## Overview

This project focuses on Power BI foundations using the Capstone Customers and Orders datasets. The work covers data import and cleaning, data modelling, relationships, DAX measures, and basic report validation.

## Dataset

* `Capstone Customers.csv`
* `Capstone Orders.csv`

## Tasks Completed

### Power Query

* Imported Customers and Orders tables
* Trimmed whitespace
* Standardised text casing for Region, Segment, and Category
* Set appropriate data types
* Removed duplicate rows
* Verified:

  * Region: **5 distinct values**
  * Category: **6 distinct values**

### Data Model

* Created a relationship using `CustomerID`
* Relationship: **One-to-Many**
* Filter direction: **Customers → Orders**
* Included the Model View screenshot

### DAX Measures

Created the following 5 measures:

1. Total Sales
2. Total Profit
3. Average Order Value
4. Profit Margin %
5. % of Total Sales

### Report Verification

* Created a table visual with:

  * Region
  * Total Sales
  * Total Profit
  * Profit Margin %
* Added a Segment slicer
* Verified that the report values change when using the slicer

### Python Cross-Check

Power BI Total Sales was cross-checked with Python.

**Total Sales: 103644.7**

## Files

* `day14_powerbi_model.pbix` – Power BI model and report
* `day14_powerbi_model.png` – Model View screenshot
* `day14_total_sales_verification.py` – Python verification
* `Capstone Customers.csv` – Customers dataset
* `Capstone Orders.csv` – Orders dataset

## Tools Used

* Power BI Desktop
* Power Query
* DAX
* Python
* Pandas

## Author

Nikhil Chougale# Day 14 – Power BI Foundations

## Overview

This project focuses on Power BI foundations using the Capstone Customers and Orders datasets. The work covers data import and cleaning, data modelling, relationships, DAX measures, and basic report validation.

## Dataset

* `Capstone Customers.csv`
* `Capstone Orders.csv`

## Tasks Completed

### Power Query

* Imported Customers and Orders tables
* Trimmed whitespace
* Standardised text casing for Region, Segment, and Category
* Set appropriate data types
* Removed duplicate rows
* Verified:

  * Region: **5 distinct values**
  * Category: **6 distinct values**

### Data Model

* Created a relationship using `CustomerID`
* Relationship: **One-to-Many**
* Filter direction: **Customers → Orders**
* Included the Model View screenshot

### DAX Measures

Created the following 5 measures:

1. Total Sales
2. Total Profit
3. Average Order Value
4. Profit Margin %
5. % of Total Sales

### Report Verification

* Created a table visual with:

  * Region
  * Total Sales
  * Total Profit
  * Profit Margin %
* Added a Segment slicer
* Verified that the report values change when using the slicer

### Python Cross-Check

Power BI Total Sales was cross-checked with Python.

**Total Sales: 103644.7**

## Files

* `day14_powerbi_model.pbix` – Power BI model and report
* `day14_powerbi_model.png` – Model View screenshot
* `day14_total_sales_verification.py` – Python verification
* `Capstone Customers.csv` – Customers dataset
* `Capstone Orders.csv` – Orders dataset

## Tools Used

* Power BI Desktop
* Power Query
* DAX
* Python
* Pandas

## Author

Nikhil Chougale
