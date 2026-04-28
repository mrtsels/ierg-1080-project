''''
 IERG 1080B Introduction to Python for Engineering Applications

 I declare that the assignment here submitted is original
 except for source material explicitly acknowledged,
 and that the same or closely related material has not been
 previously submitted for another course.
 I also acknowledge that I am aware of University policy and
 regulations on honesty in academic work, and of the disciplinary
 guidelines and procedures applicable to breaches of such
 policy and regulations, as contained in the website.

 University Guideline on Academic Honesty:
   http://www.cuhk.edu.hk/policy/academichonesty/

 Student Name : ZHOU, Yingchen
 Student ID   : 1155256844
 Class/Section: IERG1080B
 Date         : 10/4/2026
'''

# TODO: Add/Modify imports if necessary. You shall only use: 
# numpy, pandas, matplotlib, seaborn, scipy, and the built-in Python modules. 
# Consult the teaching team if you need to use other modules/libraries.
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
from pandas import Series, DataFrame
import os
from datetime import datetime

# TODO: Task 1
def preprocess() -> list[DataFrame]:
    folders = [f for f in os.listdir() if os.path.isdir(f)]
    folders.sort()
    all_dfs = {}

    for folder in folders:
        max_f = min_f = mean_f = rf_f = None

        for f in os.listdir(folder):
            path_f = os.path.join(folder, f)
            if f.startswith("CLMMAXT"):
                max_f = path_f
            elif f.startswith("CLMMINT"):
                min_f = path_f
            elif f.startswith("CLMTEMP"):
                mean_f = path_f
            elif f.endswith("RF_ALL.csv"):
                rf_f = path_f
        
        if not all([max_f, min_f, mean_f, rf_f]): continue

        df_max = read_temp_file(max_f, 'maxTemp')
        df_min = read_temp_file(min_f, 'minTemp')
        df_mean = read_temp_file(mean_f, 'meanTemp')
        df_rf = read_rf_file(rf_f)

        df = df_max.merge(df_min, on='Date', how='outer') 
        df = df.merge(df_mean, on='Date', how='outer')
        df = df.merge(df_rf[['Date', 'RF']], on='Date', how='outer')
        df['Date'] = pd.to_datetime(df['Date'], errors='coerce')
        df = df.dropna(subset=['Date'])

        start_date = datetime(2005, 1, 1)
        end_date = datetime(2025, 12, 31)
        df = df[(df['Date'] >= start_date) & (df['Date'] <= end_date)]
        df.sort_values('Date', inplace=True)
        df.reset_index(drop=True, inplace=True)

        all_dfs[folder] = df
        
    for folder in sorted(all_dfs.keys()):
        df = all_dfs[folder]
        missing_days = df[['minTemp', 'meanTemp', 'maxTemp', 'RF']].isna().any(axis=1).sum()
        print(f"{folder}: {missing_days}")

    for folder, df in all_dfs.items():
        all_dfs[folder] = fill_temperature(df)
    
    all_dfs = fill_rf_across_stations(all_dfs)
    
    result = [all_dfs[folder] for folder in sorted(all_dfs.keys())]
    return result


def read_temp_file(file_path: str, column_name: str) -> DataFrame:

    df = pd.read_csv(file_path, skiprows=2, encoding='utf-8-sig')
    
    date_cols = list(df.columns[:3])
    df['Date'] = pd.to_datetime(
        df[date_cols].rename(
            columns={date_cols[0]: 'year', date_cols[1]: 'month', date_cols[2]: 'day'}
        ),
        errors='coerce'
    )
    df = df.dropna(subset=['Date'])
    
    df[column_name] = df[df.columns[3]].astype(str).str.replace(' C', '', regex=False)
    df[column_name] = pd.to_numeric(df[column_name], errors='coerce')
    
    completeness_col = next((c for c in df.columns if 'Completeness' in str(c)), None)
    if completeness_col is not None:
        valid_mask = df[completeness_col].isin(['C', '#'])
        df.loc[~valid_mask, column_name] = pd.NA
    
    return df[['Date', column_name]]


def read_rf_file(file_path: str) -> DataFrame:
    df_rf = pd.read_csv(file_path, skiprows=2, encoding='utf-8-sig')
    
    date_cols = list(df_rf.columns[:3])
    df_rf['Date'] = pd.to_datetime(
        df_rf[date_cols].rename(
            columns={date_cols[0]: 'year', date_cols[1]: 'month', date_cols[2]: 'day'}
        ),
        errors='coerce'
    )
    df_rf = df_rf.dropna(subset=['Date'])
    
    def parse_rf(value):
        if pd.isna(value):
            return pd.NA
        value_str = str(value).strip()
        if value_str == 'Trace':
            return pd.NA
        try:
            return float(value_str)
        except ValueError:
            return pd.NA
    
    df_rf['RF'] = df_rf[df_rf.columns[3]].apply(parse_rf)
    df_rf['RF'] = pd.to_numeric(df_rf['RF'], errors='coerce')
    
    completeness_col = next((c for c in df_rf.columns if 'Completeness' in str(c)), None)
    if completeness_col is not None:
        valid_mask = df_rf[completeness_col].isin(['C', '#'])
        df_rf.loc[~valid_mask, 'RF'] = pd.NA
    
    df_rf['RF'] = df_rf['RF'].astype('float64')
    return df_rf[['Date', 'RF']]


def fill_temperature(df: DataFrame) -> DataFrame:
    df = df.copy()
    
    for i in range(len(df)):
        if pd.isna(df.loc[i, 'minTemp']):
            if i > 0:
                prev_min = df.loc[i-1, 'minTemp']
                mean_t = df.loc[i, 'meanTemp']
                if not pd.isna(prev_min):
                    if pd.isna(mean_t) or prev_min <= mean_t:
                        df.loc[i, 'minTemp'] = prev_min
        
        if pd.isna(df.loc[i, 'maxTemp']):
            if i > 0:
                prev_max = df.loc[i-1, 'maxTemp']
                mean_t = df.loc[i, 'meanTemp']
                if not pd.isna(prev_max):
                    if pd.isna(mean_t) or prev_max >= mean_t:
                        df.loc[i, 'maxTemp'] = prev_max
        
        if pd.isna(df.loc[i, 'meanTemp']):
            min_t = df.loc[i, 'minTemp']
            max_t = df.loc[i, 'maxTemp']
            if not pd.isna(min_t) and not pd.isna(max_t):
                df.loc[i, 'meanTemp'] = (min_t + max_t) / 2
    
    return df


def fill_rf_across_stations(all_dfs: dict) -> dict:
    stations = list(all_dfs.keys())
    
    for station in stations:
        df = all_dfs[station].copy()
        other_stations = [s for s in stations if s != station]
        
        if len(other_stations) == 0:
            continue
        
        for idx, row in df.iterrows():
            if pd.isna(row['RF']):
                date = row['Date']
                other_rfs = []
                
                for other in other_stations:
                    other_df = all_dfs[other]
                    other_rf_series = other_df.loc[other_df['Date'] == date, 'RF']
                    if len(other_rf_series) > 0:
                        val = other_rf_series.iat[0]
                        if pd.notna(val):
                            other_rfs.append(val)
                
                if len(other_rfs) >= 1:
                    df.loc[idx, 'RF'] = sum(other_rfs) / len(other_rfs)
        
        all_dfs[station] = df
    
    return all_dfs


def ensure_date_column(df: DataFrame) -> DataFrame:
    if 'Date' in df.columns and not pd.api.types.is_datetime64_any_dtype(df['Date']):
        df = df.copy()
        df['Date'] = pd.to_datetime(df['Date'], errors='coerce')
    return df

# TODO: Task 2

def monthlyAvg(df: DataFrame) -> DataFrame:
    df = ensure_date_column(df)
    monthly_avg = df.groupby(df['Date'].dt.month).agg({
        'meanTemp': 'mean',
        'RF': 'mean'
    })
    monthly_avg = monthly_avg.reindex(range(1, 13))

    month_names = ['January', 'February', 'March', 'April', 'May', 'June',
                   'July', 'August', 'September', 'October', 'November', 'December']
    monthly_avg.index = month_names
    monthly_avg.index.name = 'Month'

    monthly_avg['meanTemp'] = (
    monthly_avg['meanTemp']
    .apply(lambda x: float(f"{x:.6g}") if pd.notna(x) else np.nan)
    ).astype('float64')
    monthly_avg['RF'] = (
    monthly_avg['RF']
    .apply(lambda x: float(f"{x:.6g}") if pd.notna(x) else np.nan)
    ).astype('float64')

    return monthly_avg

def quarterlyAvg(df: DataFrame) -> DataFrame:
    df = ensure_date_column(df)
    quarterly_avg = df.groupby(df['Date'].dt.quarter).agg({
        'meanTemp': 'mean',
        'RF': 'mean'
    })
    quarterly_avg = quarterly_avg.reindex(range(1, 5))
    quarterly_avg.index.name = 'Quarter'

    quarterly_avg['meanTemp'] = (
    quarterly_avg['meanTemp']
    .apply(lambda x: float(f"{x:.6g}") if pd.notna(x) else np.nan)
    ).astype('float64')
    quarterly_avg['RF'] = (
    quarterly_avg['RF']
    .apply(lambda x: float(f"{x:.6g}") if pd.notna(x) else np.nan)
    ).astype('float64')

    return quarterly_avg

def maxRFDay(df: DataFrame) -> tuple[str, float]:
    df = ensure_date_column(df).dropna(subset=['RF'])
    max_row = df.loc[df['RF'].idxmax()]
    date_str = max_row['Date'].strftime("%d %b, %Y")
    return (date_str, float(max_row['RF']))

def maxRFAllYear(df: DataFrame, date : bool = False) -> list[float] | list[tuple[str, float]]:
    df = ensure_date_column(df)
    df['Year'] = df['Date'].dt.year
    
    result = []
    for year in range(2005, 2026):
        year_df = df[df['Year'] == year]
        if year_df.empty:
            if date:
                result.append((np.nan, None))
            else:
                result.append(np.nan)
            continue
        max_row = year_df.loc[year_df['RF'].idxmax()]
        
        rf_value = max_row['RF']
        
        if date:
            date_obj = pd.to_datetime(max_row['Date'], errors='coerce')
            date_str = date_obj.strftime("%Y-%m-%d")
            result.append((rf_value, date_str))
        else:
            result.append(rf_value)
    
    return result

def maxRFAllMonth(df: DataFrame, date : bool = False) -> list[float] | list[tuple[str, float]]:
    df = ensure_date_column(df)
    df['Month'] = df['Date'].dt.month
    
    result = []
    
    for month in range(1, 13):
        month_df = df[df['Month'] == month]
        
        if month_df.empty:
            if date:
                result.append((float('nan'), None))
            else:
                result.append(float('nan'))
            continue
        
        max_row = month_df.loc[month_df['RF'].idxmax()]
        rf_value = max_row['RF']
        
        if date:
            date_obj = pd.to_datetime(max_row['Date'], errors='coerce')
            date_str = date_obj.strftime("%Y-%m-%d")
            result.append((rf_value, date_str))
        else:
            result.append(rf_value)
    
    return result

def numColdDays(df: DataFrame) -> list[int]:
    df = ensure_date_column(df)
    df['Year'] = df['Date'].dt.year
    df['IsCold'] = df['minTemp'] <= 12.0
    
    cold_counts = df.groupby('Year')['IsCold'].sum()
    
    result = []
    for year in range(2005, 2026):
        if year in cold_counts.index:
            result.append(int(cold_counts[year]))
        else:
            result.append(0)
    
    return result

def numHotDays(df: DataFrame) -> list[int]:
    df = ensure_date_column(df)
    df['Year'] = df['Date'].dt.year
    df['IsHot'] = df['maxTemp'] >= 33.0
    
    hot_counts = df.groupby('Year')['IsHot'].sum()
    
    result = []
    for year in range(2005, 2026):
        if year in hot_counts.index:
            result.append(int(hot_counts[year]))
        else:
            result.append(0)
    
    return result

#Codes for generating the plots
def plot_temperature_monthly(df: DataFrame, station_name: str):
    df = ensure_date_column(df)
    df['Month'] = df['Date'].dt.month
    monthly_max = df.groupby('Month')['maxTemp'].mean()
    monthly_mean = df.groupby('Month')['meanTemp'].mean()
    monthly_min = df.groupby('Month')['minTemp'].mean()
    
    months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun',
              'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
    
    fig, ax = plt.subplots(figsize=(10, 6))
    
    ax.plot(months, monthly_max.values, 'r-o', linewidth=2, markersize=6, label='Maximum')
    ax.plot(months, monthly_mean.values, 'g-o', linewidth=2, markersize=6, label='Mean')
    ax.plot(months, monthly_min.values, 'b-o', linewidth=2, markersize=6, label='Minimum')
    
    ax.set_xlabel('Month', fontsize=12)
    ax.set_ylabel('Temperature (°C)', fontsize=12)
    ax.set_title(f'Monthly Temperature Statistics ({station_name}, 2005-2025)', fontsize=14)
    
    ax.legend(loc='upper right')
    
    ax.grid(True, linestyle='--', alpha=0.7)
    
    return fig

def plot_rainfall_monthly(df: DataFrame, station_name: str):
    df = ensure_date_column(df)
    df['Month'] = df['Date'].dt.month
    
    monthly_total_rf = df.groupby('Month')['RF'].sum()
    
    df_rf_valid = df[df['RF'].notna()]
    monthly_rainy_days = df_rf_valid[df_rf_valid['RF'] >= 0.1].groupby('Month').size()
    
    months = range(1, 13)
    total_rf = [monthly_total_rf.get(m, 0) for m in months]
    rainy_days = [monthly_rainy_days.get(m, 0) for m in months]
    
    month_labels = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun',
                    'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
    
    fig, ax1 = plt.subplots(figsize=(10, 6))
    
    bars = ax1.bar(month_labels, total_rf, color='skyblue', alpha=0.7, label='Total Rainfall')
    ax1.set_xlabel('Month', fontsize=12)
    ax1.set_ylabel('Total Rainfall (mm)', fontsize=12, color='blue')
    ax1.tick_params(axis='y', labelcolor='blue')
    
    ax2 = ax1.twinx()
    ax2.plot(month_labels, rainy_days, 'r-o', linewidth=2, markersize=8, label='Rainy Days')
    ax2.set_ylabel('Number of Rainy Days', fontsize=12, color='red')
    ax2.tick_params(axis='y', labelcolor='red')
    
    ax1.set_title(f'Monthly Rainfall and Rainy Days ({station_name}, 2005-2025)', fontsize=14)
    
    lines1, labels1 = ax1.get_legend_handles_labels()
    lines2, labels2 = ax2.get_legend_handles_labels()
    ax1.legend(lines1 + lines2, labels1 + labels2, loc='upper left')
    
    ax1.grid(True, linestyle='--', alpha=0.3)
    
    return fig

if __name__ == "__main__":
    dfs = preprocess()
    
    stations = ['HKO', 'LFS', 'ST']
    station_dfs = {}
    for i, station in enumerate(stations):
        if i < len(dfs):
            station_dfs[station] = dfs[i]
            station_dfs[station].attrs['name'] = station
    
    # Generate and save the required figures
    for station, df in station_dfs.items():        
        fig1 = plot_temperature_monthly(df, station)
        fig1.savefig(f"plot1_{station}.png", dpi=150, bbox_inches='tight')
        plt.close(fig1)
        
        fig2 = plot_rainfall_monthly(df, station)
        fig2.savefig(f"plot2_{station}.png", dpi=150, bbox_inches='tight')
        plt.close(fig2)