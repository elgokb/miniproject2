import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


def calc_mean_erp(trial_points, ecog_data):
    """
    Calculates the mean ERP (Event Related Potential) for each of the 5 fingers.

    For each finger movement event, we extract a window of 1201 samples from the
    brain data: 200 ms before the starting point, the starting point itself, and
    1000 ms after the starting point.

    All trials for the same finger are then averaged together, giving us one
    mean ERP signal of length 1201 per finger.

    Parameters:
        trial_points (str): path to the events CSV (starting_point, peak_point, finger)
        ecog_data (str):    path to the brain signal CSV (single column, no header)

    Returns:
        fingers_erp_mean (np.ndarray): shape (5, 1201), rows ordered finger 1 -> 5
    """

    # --- Load data ---
    # trial_points must be cast to int (as specified in the instructions)
    trial_points_df = pd.read_csv(trial_points).astype(int)

    # ecog_data is loaded as-is (do NOT cast to int)
    ecog_data_array = pd.read_csv(ecog_data, header=None).values.flatten()

    # --- Define the window around each event ---
    # 200 samples before + 1 sample at start + 1000 samples after = 1201
    pre_samples = 200
    post_samples = 1000

    # --- Initialize output matrix: 5 fingers x 1201 time points ---
    fingers_erp_mean = np.zeros((5, pre_samples + 1 + post_samples))

    # --- Loop over each finger (1 through 5) ---
    for finger in range(1, 6):

        # Get all trial rows for this finger
        finger_trials = trial_points_df[trial_points_df['finger'] == finger]

        # Collect the 1201-sample brain segment for every trial of this finger
        trials_matrix = []
        for _, trial in finger_trials.iterrows():
            start = trial['starting_point']

            # Extract window: [start - 200, start + 1000] inclusive -> 1201 points
            segment = ecog_data_array[start - pre_samples : start + post_samples + 1]
            trials_matrix.append(segment)

        # Convert list of arrays into a 2D matrix (n_trials x 1201)
        trials_matrix = np.array(trials_matrix)

        # Average across all trials for this finger -> 1 row of length 1201
        fingers_erp_mean[finger - 1] = np.mean(trials_matrix, axis=0)

    # --- Plot the mean ERP for all 5 fingers ---
    # Time axis: each index = 1 ms, so range is -200 ms to +1000 ms
    time_axis = np.arange(-pre_samples, post_samples + 1)

    plt.figure(figsize=(10, 6))
    for finger in range(1, 6):
        plt.plot(time_axis, fingers_erp_mean[finger - 1], label=f'Finger {finger}')

    plt.axvline(x=0, color='black', linestyle='--', linewidth=1, label='Movement onset')
    plt.xlabel('Time (ms)')
    plt.ylabel('Amplitude (uV)')
    plt.title('Mean ERP for Each Finger Movement')
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.show()

    return fingers_erp_mean
