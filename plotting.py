"""Plotting functions for weather data visualization."""

import numpy as np
import matplotlib.pyplot as plt
import pandas as pd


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
    from project import monthlyAvg

    plt.rcParams['font.family'] = 'sans-serif'

    all_monthly_rf = []
    all_monthly_rainy_days = []

    for i, region in enumerate(region_names):
        df = dfs[i].copy()
        df['Month'] = df['Date'].apply(_get_month)
        df['Year'] = df['Date'].apply(_get_year)
        df_plot = df[(df['Year'] >= 2005) & (df['Year'] <= 2025)].copy()

        # Use monthlyAvg so rainfall follows the same aggregation rule as project.py.
        monthly_stats = monthlyAvg(df_plot)
        monthly_rf = monthly_stats['RF'].values

        # Rainy days are first counted per (Year, Month), then averaged by Month.
        df_plot['RainyDay'] = (df_plot['RF'] > 0).astype(int)
        rainy_day_per_year_month = df_plot.groupby(['Year', 'Month'])['RainyDay'].sum()
        monthly_rainy_days = rainy_day_per_year_month.groupby('Month').mean().reindex(range(1, 13)).fillna(0.0)

        all_monthly_rf.append(monthly_rf)
        all_monthly_rainy_days.append(monthly_rainy_days.values)

        fig, ax1 = plt.subplots(figsize=(10, 5))
        fig.patch.set_facecolor('#FFF8E8')
        ax1.set_facecolor('#FFF8E8')

        ax2 = ax1.twinx()

        # Bars: Total Rainfall (purple)
        ax1.bar(range(1, 13), monthly_rf,
                color='#9B59B5', alpha=0.8, width=0.6,
                label='Avg Monthly Total Rainfall (mm)', zorder=2)

        # Line: Rainy Days (dark blue)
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

        # Y-axis limits and ticks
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
    from project import monthlyAvg

    all_monthly_rf_daily = []
    all_monthly_temp = []

    for i, region in enumerate(region_names):
        df = dfs[i].copy()
        df['Month'] = df['Date'].apply(_get_month)
        df['Year'] = df['Date'].apply(_get_year)
        df_plot = df[(df['Year'] >= 2005) & (df['Year'] <= 2025)].copy()

        monthly_stats = monthlyAvg(df_plot)
        monthly_temp = monthly_stats['meanTemp'].values

        # Daily rainfall is computed per (Year, Month), then averaged by Month.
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


if __name__ == '__main__':
    from project import preprocess

    dfs = preprocess()
    regions = ['HKO', 'LFS', 'ST']

    plot_monthly_temp(dfs, regions)
    plot_monthly_rainfall(dfs, regions)
    plot_monthly_rainfall_temp(dfs, regions)
    print('Plots saved.')
