# ============================================
# Breast Cancer Wisconsin Statistical Analysis
# FINAL UPDATED VERSION (ERROR-FREE)
# ============================================

import pandas as pd
from functools import reduce

# ============================================
# 1. FILE HANDLING WITH EXCEPTION
# ============================================

def load_data(file_path):
    try:
        df = pd.read_csv(file_path)
        print("✅ File loaded successfully!\n")
        return df
    except FileNotFoundError:
        print("❌ Error: File not found.")
    except PermissionError:
        print("❌ Error: Permission denied.")
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
    return None


# ============================================
# 2. DATA EXPLORATION
# ============================================

def explore_data(df):
    print("🔹 First 10 rows:\n", df.head(10))
    print("\n🔹 Last 5 rows:\n", df.tail(5))
    print("\n🔹 Data Info:\n")
    print(df.info())

    print("\n🔹 Samples where radius_mean > 15 OR area_mean > 700:\n")
    for i in range(len(df)):
        if df.loc[i, 'radius_mean'] > 15 or df.loc[i, 'area_mean'] > 700:
            print(df.loc[i])


# ============================================
# 3. HANDLE MISSING VALUES
# ============================================

def manual_mean(column):
    total = 0
    count = 0
    for val in column:
        if pd.notnull(val):
            total += val
            count += 1
    
    if count == 0:   # 🔥 FIX FOR ZERO DIVISION
        return 0
    
    return total / count


def fill_missing_values(df):
    for col in df.columns:
        if df[col].isnull().sum() > 0:
            mean_val = manual_mean(df[col])
            df[col] = df[col].fillna(mean_val)
    print("\n✅ Missing values handled.\n")


# ============================================
# 4. CREATE NEW COLUMNS
# ============================================

def create_columns(df):
    df['Worst_Area_Mean'] = (df['area_worst'] + df['area_mean']) / 2
    df['Radius_Texture_Index'] = df['radius_mean'] * df['texture_mean']

    risk_scores = []
    for i in range(len(df)):
        if df.loc[i, 'radius_mean'] > 15 and df.loc[i, 'concavity_mean'] > 0.1:
            risk_scores.append("High")
        elif df.loc[i, 'radius_mean'] > 12:
            risk_scores.append("Medium")
        else:
            risk_scores.append("Low")

    df['MalignancyRiskScore'] = risk_scores
    print("✅ New columns created.\n")


# ============================================
# 5. RADIUS > MEAN CHECKS
# ============================================

def radius_checks(df):
    overall_mean = df['radius_mean'].mean()
    area_mean = df['area_worst'].mean()

    df['Flag'] = (df['radius_mean'] > overall_mean) & (df['area_worst'] > area_mean)

    print("\n🔹 Manual check using loops:")
    for i in range(len(df)):
        if df.loc[i, 'radius_mean'] > overall_mean and df.loc[i, 'area_worst'] > area_mean:
            print(f"Row {i} satisfies condition.")


# ============================================
# 6. REDUCE MEAN & MEDIAN
# ============================================

def reduce_mean(values):
    return reduce(lambda x, y: x + y, values) / len(values)


def reduce_median(values):
    sorted_vals = sorted(values)
    n = len(values)
    if n % 2 == 0:
        return (sorted_vals[n//2 - 1] + sorted_vals[n//2]) / 2
    else:
        return sorted_vals[n//2]


# ============================================
# 7. RECURSIVE FRACTAL DIMENSION
# ============================================

def approximate_fractal_dimension(df, index=0, accumulator=0):
    if index == len(df):
        return accumulator / len(df)

    perimeter = df.loc[index, 'perimeter_mean']
    area = df.loc[index, 'area_mean']

    approx = perimeter / (area + 1)

    return approximate_fractal_dimension(df, index + 1, accumulator + approx)


# ============================================
# 8. STATISTICS CALCULATION
# ============================================

def manual_stats(values):
    n = len(values)

    mean = sum(values) / n

    sorted_vals = sorted(values)
    if n % 2 == 0:
        median = (sorted_vals[n//2 - 1] + sorted_vals[n//2]) / 2
    else:
        median = sorted_vals[n//2]

    freq = {}
    for v in values:
        freq[v] = freq.get(v, 0) + 1
    mode = max(freq, key=freq.get)

    return mean, median, mode, min(values), max(values)


def statistics(df):
    features = ['radius_mean', 'area_mean', 'compactness_mean', 'concavity_mean']

    for feature in features:
        values = list(df[feature])

        mean, median, mode, min_val, max_val = manual_stats(values)

        print(f"\n📊 {feature.upper()}")
        print(f"Manual -> Mean:{mean}, Median:{median}, Mode:{mode}, Min:{min_val}, Max:{max_val}")

        print("Pandas ->")
        print(df[feature].describe())


# ============================================
# GROUP BY DIAGNOSIS
# ============================================

def group_by_diagnosis(df):
    groups = {'M': [], 'B': []}

    for i in range(len(df)):
        groups[df.loc[i, 'diagnosis']].append(df.loc[i, 'radius_mean'])

    for key in groups:
        print(f"\n🔹 Diagnosis {key} Avg Radius:",
              sum(groups[key]) / len(groups[key]))


# ============================================
# 9. FINAL REPORT
# ============================================

def generate_report(df):
    try:
        with open("breast_cancer_analysis_report.txt", "w") as f:
            f.write("Breast Cancer Analysis Report\n")
            f.write("="*50 + "\n\n")
            f.write(str(df.describe()))
        print("\n✅ Report generated successfully!")
    except Exception as e:
        print(f"❌ Error writing report: {e}")


# ============================================
# MAIN FUNCTION
# ============================================

def main():
    file_path = "data.csv"

    df = load_data(file_path)

    if df is not None:

        # 🔥 REMOVE USELESS COLUMN (IMPORTANT FIX)
        df.drop(columns=["Unnamed: 32"], inplace=True, errors='ignore')

        explore_data(df)
        fill_missing_values(df)
        create_columns(df)
        radius_checks(df)

        print("\n🔹 Reduce Mean (radius_mean):",
              reduce_mean(list(df['radius_mean'])))

        print("🔹 Reduce Median (radius_mean):",
              reduce_median(list(df['radius_mean'])))

        fractal = approximate_fractal_dimension(df)
        print("\n🔹 Approx Fractal Dimension:", fractal)

        print("🔹 Actual Mean Fractal Dimension:",
              df['fractal_dimension_mean'].mean())

        statistics(df)
        group_by_diagnosis(df)
        generate_report(df)


# ============================================
# RUN
# ============================================

if __name__ == "__main__":
    main()