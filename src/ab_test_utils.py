import os 
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import scipy.stats as stats # type: ignore
from statsmodels.stats.proportion import proportions_ztest # type: ignore
from typing import Tuple, Optional, Any

def load_data(filepath: str) -> pd.DataFrame:
    """
    Loads experiment data from CSV.
    """
    try:
        # read_csv has a complex overload signature that Pylance often flags
        df = pd.read_csv(filepath) # type: ignore
        return df # type: ignore
    except FileNotFoundError:
        raise FileNotFoundError(f"File not found at {filepath}.")

def calculate_metrics(df: pd.DataFrame) -> pd.DataFrame:
    """
    Calculates sample size, conversion count, and conversion rate per group.
    """
    summary = df.groupby('group')['converted'].agg(['count', 'sum', 'mean']).reset_index() # type: ignore
    summary.columns = ['Group', 'Total Visitors', 'Total Conversions', 'Conversion Rate']
    return summary # type: ignore

def perform_z_test(control_conversions: int, control_total: int, 
                   treatment_conversions: int, treatment_total: int) -> Tuple[float, float]:
    """
    Performs a two-sided Z-test for proportions.
    """
    count = np.array([treatment_conversions, control_conversions])
    nobs = np.array([treatment_total, control_total])
    
    # We cast to float and use type: ignore to handle missing library stubs
    stat, pval = proportions_ztest(count, nobs) # type: ignore
    return float(stat), float(pval) # type: ignore

def calculate_confidence_interval(treatment_conversions: int, treatment_total: int, 
                                  control_conversions: int, control_total: int, 
                                  alpha: float = 0.05) -> Tuple[float, float]:
    """
    Calculates the 95% Confidence Interval for the difference in proportions.
    """
    p_control = control_conversions / control_total
    p_treatment = treatment_conversions / treatment_total
    
    diff = p_treatment - p_control
    se = np.sqrt((p_control * (1 - p_control) / control_total) + 
                 (p_treatment * (1 - p_treatment) / treatment_total))
    
    z_score = float(stats.norm.ppf(1 - alpha / 2)) # type: ignore
    
    margin_of_error = z_score * se
    return float(diff - margin_of_error), float(diff + margin_of_error)



def plot_conversion_rates(summary_df: pd.DataFrame, output_path: Optional[str] = None) -> None:
    """
    Plots conversion rates with error bars and handles directory creation.
    """
    # 1. Automatically create directory if it doesn't exist
    if output_path:
        directory = os.path.dirname(output_path)
        if directory and not os.path.exists(directory):
            os.makedirs(directory)

    plt.figure(figsize=(8, 6)) # type: ignore
    
    summary_df['std_error'] = summary_df.apply(
        lambda x: np.sqrt(x['Conversion Rate'] * (1 - x['Conversion Rate']) / x['Total Visitors']), axis=1 # type: ignore
    )
    
    # 2. Fixed Seaborn palette warning by adding hue and legend=False
    sns.barplot(
        x='Group', 
        y='Conversion Rate', 
        data=summary_df, 
        hue='Group', 
        palette=['#a1c9f4', '#ffb482'], 
        legend=False,
        capsize=0.1
    ) # type: ignore
    
    x_pos: Any = range(len(summary_df))
    y_val: Any = summary_df['Conversion Rate']
    y_err: Any = 1.96 * summary_df['std_error']

    plt.errorbar(x=x_pos, y=y_val, yerr=y_err, fmt='none', c='black') # type: ignore

    plt.title('Conversion Rate by Group (with 95% CI)', fontsize=14) # type: ignore
    plt.ylabel('Conversion Rate') # type: ignore
    
    for index, row in summary_df.iterrows():
        label_x: Any = index
        label_y: Any = row['Conversion Rate'] + 0.005
        plt.text(label_x, label_y, f"{row['Conversion Rate']:.2%}", # type: ignore
                 color='black', ha="center", fontsize=12, fontweight='bold')

    plt.tight_layout() # type: ignore
    if output_path:
        plt.savefig(output_path) # type: ignore
        print(f"Plot saved successfully to: {output_path}")
    plt.show() # type: ignore