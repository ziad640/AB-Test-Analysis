from src.ab_test_utils import load_data, calculate_metrics, perform_z_test, plot_conversion_rates

# 1. Load the data you generated
df = load_data('data/ab_test_data.csv')

# 2. Calculate metrics
metrics = calculate_metrics(df)
print("\n--- Experiment Summary ---")
print(metrics)

# 3. Extract values for the Z-Test
# Assuming row 0 is Control and row 1 is Treatment
control_conv = int(metrics.iloc[0]['Total Conversions'])
control_total = int(metrics.iloc[0]['Total Visitors'])
treat_conv = int(metrics.iloc[1]['Total Conversions'])
treat_total = int(metrics.iloc[1]['Total Visitors'])

# 4. Run statistical test
z_stat, p_val = perform_z_test(control_conv, control_total, treat_conv, treat_total)
print(f"\nZ-Statistic: {z_stat:.4f}")
print(f"P-Value: {p_val:.4f}")

# 5. Visualize
print("\nGenerating plot...")
plot_conversion_rates(metrics, output_path='images/results_plot.png')