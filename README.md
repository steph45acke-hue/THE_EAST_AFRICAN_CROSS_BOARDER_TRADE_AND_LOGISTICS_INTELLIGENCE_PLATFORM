# East African Cross-Border Trade & Logistics Intelligence Pipeline 🚚
<p align="center">
  <img src="banner.jpg" alt="The East African Cross-Border Trade & Logistics Intelligence Platform Banner" width="100%">
</p>

---

## 📌 Project Overview
Monitoring freight flows, customs processing times, and trade metrics across East African transport corridors presents a massive data challenge. This end-to-end data pipeline was engineered to simulate, clean, structure, and visualize regional trade data from scratch, bridging raw data generation with persistent relational storage and an interactive web dashboard.

---

## 🛠️ The Problem Involved
Cross-border logistics in East Africa often suffer from fragmented data tracking, border clearance delays, and visibility gaps across major transport corridors (such as the Northern and Central corridors linking maritime ports like Mombasa and Dar es Salaam to landlocked nations). Logistics managers and trade analysts struggle to aggregate disparate shipment records, track carrier performance, and isolate customs bottlenecks efficiently.

---

## 💡 The Solution & Architecture
To solve these visibility challenges, this project builds an automated, multi-stage engineering pipeline:
1. **Synthetic Data Generation:** Programmatically generates enterprise-scale trade datasets featuring realistic carrier profiles, origin-destination corridors, shipment weights, values, and customs delay metrics.
2. **Data Cleaning & Pandas Pipeline:** Cleans missing values, standardizes data types, and computes preliminary aggregation insights.
3. **Relational Database Loading (SQL):** Automatically provisions a local MySQL database (`eac_logistics_db`) and structures the data into a persistent `fact_shipments` table via SQLAlchemy.
4. **Interactive Intelligence Dashboard:** Exposes the underlying database through a web application (`step5_logistics_app.py`) built with Streamlit for real-time filtering and exploration.

---

## 💻 Technology Used
* **Programming Language:** Python 3.14
* **Data Processing & Analytics:** Pandas, NumPy
* **Relational Database & ORM:** MySQL Server 8.0, MySQL Workbench, SQLAlchemy, MySQL Connector
* **Web Dashboard Framework:** Streamlit
* **Version Control:** Git & GitHub

---

## 📊 Pipeline Execution & Visual walkthrough

### Stage 1: Pipeline Processing, Pandas Transformations, and Database Loading
The backend pipeline handles data creation, validation, and relational insertion through structured Python scripts.

* **Data Generation & Initial Extraction:** Running the generation script produces 5,000 enterprise-grade rows with attributes like `ShipmentID`, `Origin`, `Destination`, `Carrier`, `Weight_KG`, and `Value_USD`.
  
  ![Data Generation & Extraction Preview](Screenshot%20(136).png)

* **Data Cleaning & Exploratory Data Analysis (EDA):** The cleaning script inspects dataset shapes, counts non-null entries, detects missing values in numerical columns, and fills or cleans data to ensure pipeline integrity.
  
  ![Data Cleaning & Inspection Output](Screenshot%20(137).png)
  ![Missing Value Diagnostics](Screenshot%20(138).png)
  ![Cleaned Dataset Success Log](Screenshot%20(139).png)

* **Data Merging & Terminal Aggregations:** Step 3 executes aggregations, outputting insights such as average customs delay hours by destination and total cargo weight handled by each carrier before exporting to `master_trade_data.csv`.
  
  ![Merge and Terminal Analytics](Screenshot%20(141).png)

* **MySQL Relational Database Loading:** Step 4 automatically verifies and provisions the `eac_logistics_db` database and successfully populates the `fact_shipments` table.
  
  ![SQL Loading Terminal Output](Screenshot%20(142).png)

* **Database Verification in MySQL Workbench:** Inspecting the database schema via `DESCRIBE fact_shipments;` and running preview queries confirms that fields (`ShipmentID`, `Origin`, `Destination`, `Carrier`, `Weight_KG`, `Value_USD`, `ClearanceStatus`, `DelayHours`) are properly structured and stored.
  
  ![MySQL Workbench Schema Inspection](Screenshot%20(145).jpg)
  ![MySQL Table Data Preview](Screenshot%20(146).png)

---

### Stage 2: Streamlit Interactive Dashboard UI
The frontend web application (`step5_logistics_app.py`) connects directly to the MySQL database to render a clean, high-performance executive dashboard.

* **Live Dashboard Interface:** Launching the application via Streamlit renders the master trade dataset preview, tracking all 5,000 shipments, carrier details, clearance statuses, and delay hours with responsive sidebar filters.
  
  ![Streamlit Dashboard Overview](Screenshot%20(143).png)
  ![Streamlit Master Trade Dataset Preview](Screenshot%20(144).png)

---

## 🎓 Skills Learned & Demonstrated
* **ETL Pipeline Design:** Building modular Python scripts to generate, clean, merge, and transform raw data.
* **Database Engineering:** Connecting Python applications to MySQL Server using SQLAlchemy and executing DDL/DML operations.
* **Exploratory Data Analysis:** Utilizing Pandas and NumPy to identify missing data distributions and calculate statistical summaries.
* **Full-Stack Data Visualization:** Translating backend SQL storage into an interactive, user-facing web analytics application using Streamlit.

---

## 🚀 How to Use It

### 1. Clone the Repository
```bash
git clone [https://github.com/steph45acke-hue/east_africa_logistics.git](https://github.com/steph45acke-hue/east_africa_logistics.git)
cd east_africa_logistics