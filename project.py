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

 Student Name : XIE LICHENG
 Student ID   : 1155246441
 Class/Section: IERG 1080 B
 Date         : APR 29 2026
'''

import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
from pandas import DataFrame
from datetime import date as d
import os


# =============================================================================
# Plotting functions
# =============================================================================
def _get_month(x):
    if hasattr(x, 'month'):
        return x.month
    return int(x.split('-')[1]) if isinstance(x, str) else None

def _get_year(x):
    if hasattr(x, 'year'):
        return x.year
    return int(x.split('-')[0]) if isinstance(x, str) else None

# === PLOT 1: Monthly Mean Temperature ===
def plot_monthly_temp(dfs, region_names):
    """Plot monthly min/mean/max temperature means for each region.

    Args:
        dfs: list of DataFrames from preprocess()
        region_names: list of region names e.g. ['HKO', 'LFS', 'ST']
    """
    all_min_series = []
    all_mean_series = []
    all_max_series = []

    for i, region in enumerate(region_names):
        df = dfs[i].copy()
        df['Month'] = df['Date'].apply(_get_month)
        df['Year'] = df['Date'].apply(_get_year)
        df_plot = df[(df['Year'] >= 2005) & (df['Year'] <= 2025)].copy()

        per_year_month = df_plot.groupby(['Year', 'Month']).agg({
            'minTemp': 'mean',
            'meanTemp': 'mean',
            'maxTemp': 'mean'
        })
        monthly_temp = per_year_month.groupby('Month').mean().reindex(range(1, 13))

        min_series = monthly_temp['minTemp'].values
        mean_series = monthly_temp['meanTemp'].values
        max_series = monthly_temp['maxTemp'].values

        all_min_series.append(min_series)
        all_mean_series.append(mean_series)
        all_max_series.append(max_series)

        fig, ax = plt.subplots(figsize=(10, 5))
        fig.patch.set_facecolor('#FFF8E8')
        ax.set_facecolor('#FFF8E8')

        ax.plot(range(1, 13), max_series,
                color='#1C2B5F', linewidth=2.2, marker='o', markersize=5,
                label='Avg Max Temperature', zorder=3)
        ax.plot(range(1, 13), mean_series,
                color='#355C9A', linewidth=2.2, marker='o', markersize=5,
                label='Avg Mean Temperature', zorder=3)
        ax.plot(range(1, 13), min_series,
                color='#6E8FBE', linewidth=2.2, marker='o', markersize=5,
                label='Avg Min Temperature', zorder=3)

        ax.set_xlabel('Month', fontsize=11)
        ax.set_ylabel('Temperature (°C)', fontsize=11)
        ax.set_title(f'{region} Avg Monthly Min/Mean/Max Temperature (2005-2025)',
                     fontsize=12, fontweight='bold', pad=10)
        ax.set_xticks(range(1, 13))
        ax.set_xticklabels(['J','F','M','A','M','J','J','A','S','O','N','D'])

        all_values = np.concatenate([min_series, mean_series, max_series])
        valid_values = all_values[~np.isnan(all_values)]
        if len(valid_values) > 0:
            y_min = float(valid_values.min())
            y_max = float(valid_values.max())
            pad = max((y_max - y_min) * 0.15, 1.0)
            ax.set_ylim(y_min - pad, y_max + pad)

        ax.tick_params(axis='both', labelsize=10)
        ax.spines['left'].set_color('#355C9A')
        ax.spines['bottom'].set_color('#355C9A')
        ax.spines['top'].set_visible(False)
        ax.spines['right'].set_visible(False)
        ax.grid(True, alpha=0.3, linestyle='--', zorder=1)
        ax.legend(loc='upper left', fontsize=10, framealpha=0.9)

        plt.tight_layout()
        plt.savefig(f'plot1_{region}.png', dpi=150, facecolor='#FFF8E8')
        plt.close()

    if all_min_series and all_mean_series and all_max_series:
        min_series = np.nanmean(np.vstack(all_min_series), axis=0)
        mean_series = np.nanmean(np.vstack(all_mean_series), axis=0)
        max_series = np.nanmean(np.vstack(all_max_series), axis=0)

        fig, ax = plt.subplots(figsize=(10, 5))
        fig.patch.set_facecolor('#FFF8E8')
        ax.set_facecolor('#FFF8E8')

        ax.plot(range(1, 13), max_series,
                color='#1C2B5F', linewidth=2.2, marker='o', markersize=5,
                label='Avg Max Temperature', zorder=3)
        ax.plot(range(1, 13), mean_series,
                color='#355C9A', linewidth=2.2, marker='o', markersize=5,
                label='Avg Mean Temperature', zorder=3)
        ax.plot(range(1, 13), min_series,
                color='#6E8FBE', linewidth=2.2, marker='o', markersize=5,
                label='Avg Min Temperature', zorder=3)

        ax.set_xlabel('Month', fontsize=11)
        ax.set_ylabel('Temperature (°C)', fontsize=11)
        ax.set_title('Hong Kong Avg Monthly Min/Mean/Max Temperature (2005-2025)',
                     fontsize=12, fontweight='bold', pad=10)
        ax.set_xticks(range(1, 13))
        ax.set_xticklabels(['J','F','M','A','M','J','J','A','S','O','N','D'])

        all_values = np.concatenate([min_series, mean_series, max_series])
        valid_values = all_values[~np.isnan(all_values)]
        if len(valid_values) > 0:
            y_min = float(valid_values.min())
            y_max = float(valid_values.max())
            pad = max((y_max - y_min) * 0.15, 1.0)
            ax.set_ylim(y_min - pad, y_max + pad)

        ax.tick_params(axis='both', labelsize=10)
        ax.spines['left'].set_color('#355C9A')
        ax.spines['bottom'].set_color('#355C9A')
        ax.spines['top'].set_visible(False)
        ax.spines['right'].set_visible(False)
        ax.grid(True, alpha=0.3, linestyle='--', zorder=1)
        ax.legend(loc='upper left', fontsize=10, framealpha=0.9)

        plt.tight_layout()
        plt.savefig('plot1_all.png', dpi=150, facecolor='#FFF8E8')
        plt.close()


# === PLOT 2: Rainy Days and Total Rainfall ===
def plot_monthly_rainfall(dfs, region_names):
    """Plot monthly rainy days and total rainfall for each region.

    Left Y-axis: monthly total rainfall per year (multi-year average, bar)
    Right Y-axis: monthly rainy days per year (multi-year average, line)

    Args:
        dfs: list of DataFrames from preprocess()
        region_names: list of region names e.g. ['HKO', 'LFS', 'ST']
    """
    plt.rcParams['font.family'] = 'sans-serif'

    all_monthly_rf = []
    all_monthly_rainy_days = []

    for i, region in enumerate(region_names):
        df = dfs[i].copy()
        df['Month'] = df['Date'].apply(_get_month)
        df['Year'] = df['Date'].apply(_get_year)
        df_plot = df[(df['Year'] >= 2005) & (df['Year'] <= 2025)].copy()

        monthly_stats = monthlyAvg(df_plot)
        monthly_rf = monthly_stats['RF'].values

        df_plot['RainyDay'] = (df_plot['RF'] > 0).astype(int)
        rainy_day_per_year_month = df_plot.groupby(['Year', 'Month'])['RainyDay'].sum()
        monthly_rainy_days = rainy_day_per_year_month.groupby('Month').mean().reindex(range(1, 13)).fillna(0.0)

        all_monthly_rf.append(monthly_rf)
        all_monthly_rainy_days.append(monthly_rainy_days.values)

        fig, ax1 = plt.subplots(figsize=(10, 5))
        fig.patch.set_facecolor('#FFF8E8')
        ax1.set_facecolor('#FFF8E8')

        ax2 = ax1.twinx()

        ax1.bar(range(1, 13), monthly_rf,
                color='#9B59B5', alpha=0.8, width=0.6,
                label='Avg Monthly Total Rainfall (mm)', zorder=2)

        ax2.plot(range(1, 13), monthly_rainy_days.values,
                 color='#1C2B5F', linewidth=2.5, marker='o',
                 markersize=6, label='Avg Monthly Rainy Days', zorder=3)

        ax1.set_xlabel('Month', fontsize=11)
        ax1.set_ylabel('Avg Monthly Total Rainfall (mm)', color='#9B59B5', fontsize=11)
        ax2.set_ylabel('Avg Monthly Rainy Days', color='#1C2B5F', fontsize=11)

        ax1.set_xticks(range(1, 13))
        ax1.set_xticklabels(['1','2','3','4','5','6','7','8','9','10','11','12'])
        ax1.tick_params(axis='both', labelsize=10)
        ax2.tick_params(axis='both', labelsize=10)

        ax1.set_ylim(0, max(monthly_rf.max() * 1.2, 1))
        ax2.set_ylim(0, max(monthly_rainy_days.max() * 1.2, 1))

        ax1.spines['left'].set_color('#9B59B5')
        ax1.spines['right'].set_color('#1C2B5F')
        ax2.spines['right'].set_color('#1C2B5F')
        ax2.spines['left'].set_visible(False)
        ax2.spines['top'].set_visible(False)
        ax1.spines['top'].set_visible(False)

        ax1.grid(True, alpha=0.3, linestyle='--', zorder=1)

        lines1, labels1 = ax1.get_legend_handles_labels()
        lines2, labels2 = ax2.get_legend_handles_labels()
        ax1.legend(lines1 + lines2, labels1 + labels2,
                    loc='upper left', fontsize=10, framealpha=0.9)

        plt.title(f'{region} Avg Monthly Rainfall and Rainy Days (2005-2025)',
                  fontsize=12, fontweight='bold', pad=10)

        plt.tight_layout()
        plt.savefig(f'plot2_{region}.png', dpi=150, facecolor='#FFF8E8')
        plt.close()

    if all_monthly_rf and all_monthly_rainy_days:
        monthly_rf = np.nanmean(np.vstack(all_monthly_rf), axis=0)
        monthly_rainy_days = np.nanmean(np.vstack(all_monthly_rainy_days), axis=0)

        fig, ax1 = plt.subplots(figsize=(10, 5))
        fig.patch.set_facecolor('#FFF8E8')
        ax1.set_facecolor('#FFF8E8')

        ax2 = ax1.twinx()

        ax1.bar(range(1, 13), monthly_rf,
                color='#9B59B5', alpha=0.8, width=0.6,
                label='Avg Monthly Total Rainfall (mm)', zorder=2)

        ax2.plot(range(1, 13), monthly_rainy_days,
                 color='#1C2B5F', linewidth=2.5, marker='o',
                 markersize=6, label='Avg Monthly Rainy Days', zorder=3)

        ax1.set_xlabel('Month', fontsize=11)
        ax1.set_ylabel('Avg Monthly Total Rainfall (mm)', color='#9B59B5', fontsize=11)
        ax2.set_ylabel('Avg Monthly Rainy Days', color='#1C2B5F', fontsize=11)

        ax1.set_xticks(range(1, 13))
        ax1.set_xticklabels(['1','2','3','4','5','6','7','8','9','10','11','12'])
        ax1.tick_params(axis='both', labelsize=10)
        ax2.tick_params(axis='both', labelsize=10)

        ax1.set_ylim(0, max(monthly_rf.max() * 1.2, 1))
        ax2.set_ylim(0, max(monthly_rainy_days.max() * 1.2, 1))

        ax1.spines['left'].set_color('#9B59B5')
        ax1.spines['right'].set_color('#1C2B5F')
        ax2.spines['right'].set_color('#1C2B5F')
        ax2.spines['left'].set_visible(False)
        ax2.spines['top'].set_visible(False)
        ax1.spines['top'].set_visible(False)

        ax1.grid(True, alpha=0.3, linestyle='--', zorder=1)

        lines1, labels1 = ax1.get_legend_handles_labels()
        lines2, labels2 = ax2.get_legend_handles_labels()
        ax1.legend(lines1 + lines2, labels1 + labels2,
                   loc='upper left', fontsize=10, framealpha=0.9)

        plt.title('Hong Kong Avg Monthly Rainfall and Rainy Days (2005-2025)',
                  fontsize=12, fontweight='bold', pad=10)

        plt.tight_layout()
        plt.savefig('plot2_all.png', dpi=150, facecolor='#FFF8E8')
        plt.close()


# === PLOT 3: Daily Average Rainfall and Mean Temperature ===
def plot_monthly_rainfall_temp(dfs, region_names):
    """Plot monthly daily average rainfall and mean temperature for each region.

    Left Y-axis: monthly daily average rainfall per year (multi-year average, bar)
    Right Y-axis: monthly mean temperature per year (multi-year average, line)

    Args:
        dfs: list of DataFrames from preprocess()
        region_names: list of region names e.g. ['HKO', 'LFS', 'ST']
    """
    all_monthly_rf_daily = []
    all_monthly_temp = []

    for i, region in enumerate(region_names):
        df = dfs[i].copy()
        df['Month'] = df['Date'].apply(_get_month)
        df['Year'] = df['Date'].apply(_get_year)
        df_plot = df[(df['Year'] >= 2005) & (df['Year'] <= 2025)].copy()

        monthly_stats = monthlyAvg(df_plot)
        monthly_temp = monthly_stats['meanTemp'].values

        per_year_month = df_plot.groupby(['Year', 'Month']).agg({'RF': 'sum', 'Date': 'count'})
        per_year_month['RF_daily'] = per_year_month['RF'] / per_year_month['Date']
        monthly_rf_daily = per_year_month.groupby('Month')['RF_daily'].mean().reindex(range(1, 13)).fillna(0.0)

        all_monthly_rf_daily.append(monthly_rf_daily.values)
        all_monthly_temp.append(monthly_temp)

        fig, ax1 = plt.subplots(figsize=(10, 5))
        fig.patch.set_facecolor('#FFF8E8')
        ax1.set_facecolor('#FFF8E8')

        ax2 = ax1.twinx()
        months = ['J','F','M','A','M','J','J','A','S','O','N','D']

        ax1.bar(range(1, 13), monthly_rf_daily.values,
                alpha=0.8, width=0.6, color='#9B59B5',
                label='Avg Daily Rainfall (mm/day)', zorder=2)
        ax2.plot(range(1, 13), monthly_temp,
                 marker='o', linewidth=2.5, markersize=6, color='#1C2B5F',
                 label='Avg Mean Temperature (°C)', zorder=3)

        ax1.set_xlabel('Month', fontsize=11)
        ax1.set_ylabel('Avg Daily Rainfall (mm/day)', color='#9B59B5', fontsize=11)
        ax2.set_ylabel('Avg Mean Temperature (°C)', color='#1C2B5F', fontsize=11)
        ax1.set_xticks(range(1, 13))
        ax1.set_xticklabels(months)
        ax1.tick_params(axis='both', labelsize=10)
        ax2.tick_params(axis='both', labelsize=10)

        ax1.set_ylim(0, max(monthly_rf_daily.max() * 1.2, 1))
        temp_min = float(np.nanmin(monthly_temp)) if len(monthly_temp) else 0.0
        temp_max = float(np.nanmax(monthly_temp)) if len(monthly_temp) else 1.0
        span = max(temp_max - temp_min, 2.0)
        ax2.set_ylim(temp_min - span * 0.15, temp_max + span * 0.15)

        ax1.spines['left'].set_color('#9B59B5')
        ax1.spines['right'].set_color('#1C2B5F')
        ax2.spines['right'].set_color('#1C2B5F')
        ax2.spines['left'].set_visible(False)
        ax2.spines['top'].set_visible(False)
        ax1.spines['top'].set_visible(False)

        ax1.grid(True, alpha=0.3, linestyle='--', zorder=1)

        plt.title(f'{region} Avg Monthly Daily Rainfall and Temperature (2005-2025)',
                  fontsize=12, fontweight='bold', pad=10)
        lines1, labels1 = ax1.get_legend_handles_labels()
        lines2, labels2 = ax2.get_legend_handles_labels()
        ax1.legend(lines1 + lines2, labels1 + labels2,
                   loc='upper left', fontsize=10, framealpha=0.9)
        plt.tight_layout()
        plt.savefig(f'plot3_{region}.png', dpi=150, facecolor='#FFF8E8')
        plt.close()

    if all_monthly_rf_daily and all_monthly_temp:
        monthly_rf_daily = np.nanmean(np.vstack(all_monthly_rf_daily), axis=0)
        monthly_temp = np.nanmean(np.vstack(all_monthly_temp), axis=0)

        fig, ax1 = plt.subplots(figsize=(10, 5))
        fig.patch.set_facecolor('#FFF8E8')
        ax1.set_facecolor('#FFF8E8')

        ax2 = ax1.twinx()
        months = ['J','F','M','A','M','J','J','A','S','O','N','D']

        ax1.bar(range(1, 13), monthly_rf_daily,
                alpha=0.8, width=0.6, color='#9B59B5',
                label='Avg Daily Rainfall (mm/day)', zorder=2)
        ax2.plot(range(1, 13), monthly_temp,
                 marker='o', linewidth=2.5, markersize=6, color='#1C2B5F',
                 label='Avg Mean Temperature (°C)', zorder=3)

        ax1.set_xlabel('Month', fontsize=11)
        ax1.set_ylabel('Avg Daily Rainfall (mm/day)', color='#9B59B5', fontsize=11)
        ax2.set_ylabel('Avg Mean Temperature (°C)', color='#1C2B5F', fontsize=11)
        ax1.set_xticks(range(1, 13))
        ax1.set_xticklabels(months)
        ax1.tick_params(axis='both', labelsize=10)
        ax2.tick_params(axis='both', labelsize=10)

        ax1.set_ylim(0, max(monthly_rf_daily.max() * 1.2, 1))
        temp_min = float(np.nanmin(monthly_temp)) if len(monthly_temp) else 0.0
        temp_max = float(np.nanmax(monthly_temp)) if len(monthly_temp) else 1.0
        span = max(temp_max - temp_min, 2.0)
        ax2.set_ylim(temp_min - span * 0.15, temp_max + span * 0.15)

        ax1.spines['left'].set_color('#9B59B5')
        ax1.spines['right'].set_color('#1C2B5F')
        ax2.spines['right'].set_color('#1C2B5F')
        ax2.spines['left'].set_visible(False)
        ax2.spines['top'].set_visible(False)
        ax1.spines['top'].set_visible(False)

        ax1.grid(True, alpha=0.3, linestyle='--', zorder=1)

        plt.title('Hong Kong Avg Monthly Daily Rainfall and Temperature (2005-2025)',
                  fontsize=12, fontweight='bold', pad=10)
        lines1, labels1 = ax1.get_legend_handles_labels()
        lines2, labels2 = ax2.get_legend_handles_labels()
        ax1.legend(lines1 + lines2, labels1 + labels2,
                   loc='upper left', fontsize=10, framealpha=0.9)
        plt.tight_layout()
        plt.savefig('plot3_all.png', dpi=150, facecolor='#FFF8E8')
        plt.close()

def preprocess() -> list[DataFrame]:
    current_dir = os.getcwd()
    folders = [f for f in os.listdir(current_dir)
               if os.path.isdir(os.path.join(current_dir, f))
               and not f.startswith('.')
               and f != '__pycache__']
    folders.sort()
    dataframes = {}
    for folder in folders:
        folder_path = os.path.join(current_dir, folder)
        files = os.listdir(folder_path)

        temp_data = {}
        for f in files:
            if f.startswith('CLMMAXT'):
                temp_data['maxTemp'] = f
            elif f.startswith('CLMMINT'):
                temp_data['minTemp'] = f
            elif f.startswith('CLMTEMP'):
                temp_data['meanTemp'] = f
            elif f.endswith('RF_ALL.csv'):
                temp_data['RF'] = f

        if not temp_data:
            continue

        dfs_to_merge = []
        for col_name, fname in temp_data.items():
            df = pd.read_csv(os.path.join(folder_path, fname), skiprows=2, encoding='utf-8-sig')
            df.columns = ['Year', 'Month', 'Day', 'Value', 'Completeness']
            df = df[['Year', 'Month', 'Day', 'Value', 'Completeness']].copy()
            df['Year'] = pd.to_numeric(df['Year'], errors='coerce')
            df['Month'] = pd.to_numeric(df['Month'], errors='coerce')
            df['Day'] = pd.to_numeric(df['Day'], errors='coerce')
            df = df.dropna(subset=['Year', 'Month', 'Day'])
            df['Year'] = df['Year'].astype(int)
            df['Month'] = df['Month'].astype(int)
            df['Day'] = df['Day'].astype(int)
            df['Date'] = pd.to_datetime(df[['Year', 'Month', 'Day']], errors='coerce')
            df = df.dropna(subset=['Date'])
            df['Date'] = df['Date'].apply(lambda x: d(x.year, x.month, x.day))
            valid = df['Completeness'].isin(['C', '#'])
            for col in ['Year', 'Month', 'Day']:
                df.loc[~valid, col] = np.nan
            df.loc[~valid, 'Value'] = np.nan
            df.loc[df['Value'] == 'Trace', 'Value'] = np.nan
            df['Value'] = pd.to_numeric(df['Value'], errors='coerce')
            df = df[['Date', 'Value']].copy()
            df.rename(columns={'Value': col_name}, inplace=True)
            dfs_to_merge.append(df)

        merged = dfs_to_merge[0]
        for df in dfs_to_merge[1:]:
            merged = merged.merge(df, on='Date', how='outer')

        merged = merged[['Date', 'minTemp', 'meanTemp', 'maxTemp', 'RF']]

        start = d(2005, 1, 1)
        end = d(2025, 12, 31)
        merged = merged[(merged['Date'] >= start) & (merged['Date'] <= end)]
        merged = merged.sort_values('Date').reset_index(drop=True)

        missing_days = merged[['minTemp', 'meanTemp', 'maxTemp', 'RF']].isnull().any(axis=1).sum()
        print(f"{folder}: {missing_days}")

        for i in range(1, len(merged)):
            val = merged.loc[i, 'minTemp']
            if pd.isna(val):
                prev = merged.loc[i-1, 'minTemp']
                mean = merged.loc[i, 'meanTemp']
                try:
                    if not pd.isna(prev) and not pd.isna(mean) and float(prev) <= float(mean):
                        merged.at[i, 'minTemp'] = prev
                except (ValueError, TypeError):
                    pass

        for i in range(1, len(merged)):
            val = merged.loc[i, 'maxTemp']
            if pd.isna(val):
                prev = merged.loc[i-1, 'maxTemp']
                mean = merged.loc[i, 'meanTemp']
                try:
                    if not pd.isna(prev) and not pd.isna(mean) and float(prev) >= float(mean):
                        merged.at[i, 'maxTemp'] = prev
                except (ValueError, TypeError):
                    pass

        for i in range(len(merged)):
            val = merged.loc[i, 'meanTemp']
            if pd.isna(val):
                min_t = merged.loc[i, 'minTemp']
                max_t = merged.loc[i, 'maxTemp']
                try:
                    if not pd.isna(min_t) and not pd.isna(max_t):
                        merged.at[i, 'meanTemp'] = (float(min_t) + float(max_t)) / 2
                except (ValueError, TypeError):
                    pass

        dataframes[folder] = merged[['Date', 'minTemp', 'meanTemp', 'maxTemp', 'RF']]

    for folder, merged in dataframes.items():
        other_dfs = [df for name, df in dataframes.items() if name != folder]
        for i in range(len(merged)):
            if pd.isna(merged.loc[i, 'RF']):
                vals = []
                day = merged.loc[i, 'Date']
                for other_df in other_dfs:
                    match = other_df[other_df['Date'] == day]
                    if not match.empty:
                        rv = match.iloc[0]['RF']
                        if not pd.isna(rv):
                            vals.append(float(rv))
                if vals:
                    merged.at[i, 'RF'] = float(np.mean(vals))
    return [dataframes[f] for f in sorted(dataframes.keys())]

def monthlyAvg(df: DataFrame) -> DataFrame:
    df = df.copy()
    df['Year'] = df['Date'].apply(_get_year)
    df['Month'] = df['Date'].apply(_get_month)
    df = df[(df['Year'] >= 2005) & (df['Year'] <= 2025)]
    df['meanTemp'] = pd.to_numeric(df['meanTemp'], errors='coerce')
    df['RF'] = pd.to_numeric(df['RF'], errors='coerce')
    per_year_month = df.groupby(['Year', 'Month']).agg({'meanTemp': 'mean', 'RF': 'sum'})
    result = per_year_month.groupby('Month').agg({'meanTemp': 'mean', 'RF': 'mean'})
    result = result.reindex(range(1, 13))
    result = result[['meanTemp', 'RF']].astype('float64').round(6)
    result.index = ['January', 'February', 'March', 'April', 'May', 'June',
                    'July', 'August', 'September', 'October', 'November', 'December']
    return result

def quarterlyAvg(df: DataFrame) -> DataFrame:
    df = df.copy()
    date_series = pd.to_datetime(df['Date'], errors='coerce')
    df['Year'] = date_series.dt.year
    df['Month'] = date_series.dt.month
    df = df[(df['Year'] >= 2005) & (df['Year'] <= 2025)]
    df['Quarter'] = date_series.dt.quarter
    df['meanTemp'] = pd.to_numeric(df['meanTemp'], errors='coerce')
    df['RF'] = pd.to_numeric(df['RF'], errors='coerce')

    # meanTemp: treat all daily records in each quarter across 21 years as one group.
    quarterly_mean_temp = df.groupby('Quarter')['meanTemp'].mean()

    # RF: keep original logic (per-year quarter total, then mean over 21 years).
    per_year_quarter_rf = df.groupby(['Year', 'Quarter'])['RF'].sum()
    quarterly_total_rf_21y = per_year_quarter_rf.groupby('Quarter').sum(min_count=1)
    quarterly_mean_rf_21y = quarterly_total_rf_21y / 21

    result = pd.DataFrame({'meanTemp': quarterly_mean_temp, 'RF': quarterly_mean_rf_21y})
    result = result.reindex([1, 2, 3, 4])
    result = result[['meanTemp', 'RF']].astype('float64').round(6)
    return result

def maxRFDay(df: DataFrame) -> tuple[str, float]:
    idx = df['RF'].idxmax()
    dt_val = df.loc[idx, 'Date']
    if hasattr(dt_val, 'strftime'):
        date_str = dt_val.strftime('%d %b, %Y')
    else:
        from datetime import datetime
        dt_val = datetime.strptime(dt_val, '%Y-%m-%d')
        date_str = dt_val.strftime('%d %b, %Y')
    return (date_str, df.loc[idx, 'RF'])


def maxRFAllYear(df: DataFrame, date: bool = False) -> list[float] | list[tuple[float, str]]:
    df = df.copy()
    df['Year'] = df['Date'].apply(_get_year)
    df = df[(df['Year'] >= 2005) & (df['Year'] <= 2025)]
    result = []
    for year in range(2005, 2026):
        year_df = df[df['Year'] == year]
        if year_df.empty:
            result.append((np.nan, '') if date else np.nan)
        else:
            idx = year_df['RF'].idxmax()
            rf = year_df.loc[idx, 'RF']
            if date:
                d_val = year_df.loc[idx, 'Date']
                if hasattr(d_val, 'strftime'):
                    d_val = d_val.strftime('%Y-%m-%d')
                else:
                    d_val = d_val
                result.append((rf, d_val))
            else:
                result.append(rf)
    return result


def maxRFAllMonth(df: DataFrame, date: bool = False) -> list[float] | list[tuple[float, str]]:
    df = df.copy()
    df['Year'] = df['Date'].apply(_get_year)
    df['Month'] = df['Date'].apply(_get_month)
    df = df[(df['Year'] >= 2005) & (df['Year'] <= 2025)]
    result = []
    for month in range(1, 13):
        month_df = df[df['Month'] == month]
        if month_df.empty:
            result.append((np.nan, '') if date else np.nan)
        else:
            idx = month_df['RF'].idxmax()
            rf = month_df.loc[idx, 'RF']
            if date:
                d_val = month_df.loc[idx, 'Date']
                if hasattr(d_val, 'strftime'):
                    d_val = d_val.strftime('%Y-%m-%d')
                result.append((rf, d_val))
            else:
                result.append(rf)
    return result


def numColdDays(df: DataFrame) -> list[int]:
    df = df.copy()
    df['Year'] = df['Date'].apply(_get_year)
    df = df[(df['Year'] >= 2005) & (df['Year'] <= 2025)]
    return [(df[df['Year'] == y]['minTemp'] <= 12.0).sum() for y in range(2005, 2026)]


def numHotDays(df: DataFrame) -> list[int]:
    df = df.copy()
    df['Year'] = df['Date'].apply(_get_year)
    df = df[(df['Year'] >= 2005) & (df['Year'] <= 2025)]
    return [(df[df['Year'] == y]['maxTemp'] >= 33.0).sum() for y in range(2005, 2026)]

if __name__ == "__main__":
    dfs = preprocess()
    regions = ['HKO', 'LFS', 'ST']

    print(monthlyAvg(dfs[2]))
    print(quarterlyAvg(dfs[2]))

    plot_monthly_temp(dfs, regions)
    plot_monthly_rainfall(dfs, regions)
    plot_monthly_rainfall_temp(dfs, regions)
    print('Plots saved.')