# 🏠 Saudi Arabia Real Estate Dashboard

An interactive data analysis and visualization dashboard built with **Python**, **Plotly**, and **Streamlit**, analyzing the Saudi Arabia rental market using real listing data from Aqar.fm.

---

## 📊 Live Dashboard Preview

![Dashboard Preview](preview.png)

---

## 🎯 Project Overview

This project analyzes **3,700+ real rental listings** across major Saudi cities including Riyadh, Jeddah, Dammam, and Al Khobar. The goal is to uncover pricing patterns, market trends, and key factors affecting rental prices in Saudi Arabia.

---

## 🔍 Key Insights

-**Al Khobar** has the highest average rental prices among all cities

- Properties with **5 bedrooms** are the most common listing type

-**Property size** has a moderate positive correlation with rental price

-**80%** of listings fall between **55,000 – 100,000 SAR/year**

---

## 🛠️ Tech Stack

| Tool | Purpose |

|---|---|

| Python 3 | Core programming language |

| Pandas | Data loading and cleaning |

| Plotly | Interactive charts and visualizations |

| Streamlit | Web dashboard framework |

| Jupyter Notebook | Exploratory analysis |

---

## 📁 Project Structure

```

saudi-realestate-analysis/

│

├── SA_Aqar.csv                  ← Raw dataset (Aqar.fm listings)

├── SA_Aqar_cleaned.csv          ← Cleaned dataset

│

├── 01_exploration.ipynb         ← Step 1: Data exploration

├── 02_cleaning.ipynb            ← Step 2: Data cleaning & translation

├── 03_visualization.ipynb       ← Step 3: Charts and graphs

├── app.py                       ← Step 4: Streamlit dashboard

│

└── README.md                    ← You are here

```

---

## 📈 Dashboard Features

- 🔍 **Interactive Filters** — Filter by city, bedrooms, and price range
- 💰 **KPI Metrics** — Total listings, average price, average size
- 📊 **6 Visualizations:**

  - Average rental price by city
  - Average price by number of bedrooms
  - Property size vs price (scatter)
  - Price distribution by city (box plot)
  - Feature correlation heatmap
  - Property size distribution

---

## ▶️ How to Run

**1. Clone the repository:**

```bash

gitclonehttps://github.com/Wazir0101/saudi-realestate-analysis.git

cdsaudi-realestate-analysis

```

**2. Install dependencies:**

```bash

pipinstallpandasplotlystreamlit

```

**3. Run the dashboard:**

```bash

streamlitrunapp.py

```

---

## 📦 Dataset

-**Source:** [Kaggle — Saudi Arabia Real Estate (Aqar)](https://www.kaggle.com/datasets/lama122/saudi-arabia-real-estate-aqar)

-**Size:** 3,718 listings × 24 features

-**Cities:** Riyadh, Jeddah, Dammam, Al Khobar

-**Features:** Price, size, bedrooms, bathrooms, city, district, amenities

---

## 👤 Author

**Aaqib Ibrahim**

Document Control Specialist | Data Enthusiast

[![LinkedIn] ](www.linkedin.com/in/

aaqib-ibrahim-7a701b2b0)

[![GitHub](https://img.shields.io/badge/GitHub-Wazir0101-black)](https://github.com/Wazir0101)
