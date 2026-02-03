from fingers_erp import calc_mean_erp

# --- Paths to the data files ---
# Place these CSV files in the same directory as this script
trial_points = "events_file_ordered.csv"
ecog_data = "brain_data_channel_one.csv"

# --- Run the function ---
# This computes the mean ERP, plots it, and returns the 5x1201 matrix
fingers_erp_mean = calc_mean_erp(trial_points, ecog_data)

# --- Verify the output ---
print("fingers_erp_mean shape:", fingers_erp_mean.shape)  # should be (5, 1201)
