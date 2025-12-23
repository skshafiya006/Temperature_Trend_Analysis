# Temperature Data Analysis in Python

This project analyzes historical temperature data for multiple cities using Python.  
It extracts temperature extremes, computes averages across seasons and decades, compares climate trends, and identifies cities with similar temperature patterns.

---

## 📌 Objective

- Analyze city-wise temperature records from a CSV dataset
- Identify temperature extremes and long-term climate trends
- Perform seasonal, decadal, and comparative temperature analysis

---

## 🧠 Overview

- Reads temperature data using `csv.DictReader`
- Handles missing and invalid entries robustly
- Uses reusable helper functions for clean and modular analysis
- Applies statistical techniques such as moving averages and linear regression

---

## 🧩 Functions Implemented

### 1. `find_temperature_extremes()`
- Finds the hottest and coldest months for a given city
- Ignores invalid or missing temperature entries
- Returns dates and corresponding extreme temperatures
- Raises an error if the city is not present in the dataset

### 2. `calculate_average(rows, city, filter_func)` *(Helper Function)*
- Computes average temperature and data count for a city
- Uses a filter function to select relevant rows
- Reused across multiple analysis functions

### 3. `get_seasonal_averages()`
- Computes average temperature for a given city and season
- Supports Spring, Summer, Fall, and Winter
- Validates season and city inputs

### 4. `compare_decades()`
- Compares average temperatures between two decades
- Identifies climate trend: warming, cooling, or stable
- Returns averages, difference, data counts, and trend summary

### 5. `find_similar_cities()`
- Finds cities with similar average temperatures within a given tolerance
- Compares global city averages against a target city
- Returns matched cities with temperature differences

### 6. `get_temperature_trends()`
- Analyzes long-term temperature trends for a city
- Computes:
  - Annual averages
  - Moving averages
  - Overall temperature slope using linear regression
- Identifies warming and cooling periods

---

## 📊 Analysis & Visualizations

- Annual temperature distribution plots
- Moving average trend graphs
- Linear regression line showing long-term temperature change

---

## 🛠️ Technologies Used

- Python
- CSV data processing
- Statistical analysis
- Linear regression
- Data visualization (Matplotlib)

---

## 👤 Author

**Shaik Shafiya Tabassum**  
B.Tech – Electrical Engineering  
Indian Institute of Technology Madras

---

## 📄 License

This project is intended for academic and educational use.
