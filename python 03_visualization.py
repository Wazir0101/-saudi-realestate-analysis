# ============================================================
# PROJECT  : Saudi Arabia Real Estate Analysis
# FILE     : 01_exploration.py
# PURPOSE  : Load the dataset and understand what's inside it
#            This is always the FIRST step in any data project
# ============================================================


# ============================================================
# STEP 1 — IMPORT LIBRARIES
# pandas  → used to load, read, and work with data (like Excel)
# os      → used to build file paths that work on any computer
# ============================================================
import pandas as pd
import os


# ============================================================
# STEP 2 — LOAD THE DATASET
# File is in the same folder as this notebook
# So we just write the filename directly — no folder path needed
# ============================================================

df = pd.read_csv('SA_Aqar.csv', encoding='utf-8')

print("✅ Dataset loaded successfully!\n")
# ============================================================
# STEP 3 — BASIC SHAPE
# .shape tells us how many rows and columns we have
# rows = number of property listings
# columns = number of features/details per listing
# ============================================================
print("📐 Dataset Shape:")
print(f"   Rows (listings)  : {df.shape[0]}")
print(f"   Columns (features): {df.shape[1]}")
print()

# ============================================================
# STEP 4 — COLUMN NAMES
# This shows us every column in the dataset
# So we know what information is available to work with
# ============================================================
print("📋 Column Names:")
for col in df.columns:
    print(f"   → {col}")
print()


# ============================================================
# STEP 5 — FIRST 5 ROWS
# .head() shows the first 5 rows of the dataset
# This gives us a preview of what the actual data looks like
# ============================================================
print("👀 First 5 Rows of Data:")
print(df.head())
print()


# ============================================================
# STEP 6 — DATA TYPES
# .dtypes tells us what type each column is
# int/float = numbers   |   object = text/categories
# This matters because we clean numbers differently than text
# ============================================================
print("🔢 Column Data Types:")
print(df.dtypes)
print()


# ============================================================
# STEP 7 — MISSING VALUES
# .isnull().sum() counts how many empty/blank cells exist
# in each column. Missing values must be handled before
# we can visualize or analyze the data properly.
# ============================================================
print("❓ Missing Values Per Column:")
missing = df.isnull().sum()
missing = missing[missing > 0]  # only show columns that HAVE missing values

if missing.empty:
    print("   No missing values found! ✅")
else:
    print(missing)
print()


# ============================================================
# STEP 8 — BASIC STATISTICS
# .describe() shows min, max, average, etc. for number columns
# This helps us spot weird values like a price of 0 or -1
# ============================================================
print("📊 Basic Statistics for Numeric Columns:")
print(df.describe())
print()


# ============================================================
# STEP 9 — UNIQUE CITIES
# We check which cities are in our dataset
# Since this is a Saudi dataset we expect Riyadh, Jeddah etc.
# ============================================================
if 'city' in df.columns:
    print("🏙️ Cities in Dataset:")
    print(df['city'].value_counts())
elif 'City' in df.columns:
    print("🏙️ Cities in Dataset:")
    print(df['City'].value_counts())
print()

print("=" * 50)
print("✅ Day 1 Complete — You now know your dataset!")
print("   Next step → Data Cleaning (Day 2)")
print("=" * 50)