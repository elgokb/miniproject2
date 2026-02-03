# MiniProject 2 — ERP Analysis of Finger Movements

## Overview
This project computes the mean **Event Related Potential (ERP)** for each of the 5 fingers using brain signal data recorded from a single ECoG electrode. By averaging the brain response across many trials of the same finger movement, we isolate the neural signal related to that specific movement.

## Data
- **brain_data_channel_one.csv** — Single-column time series of the ECoG brain signal (465,840 samples).
- **events_file_ordered.csv** — Each row marks one finger movement trial: the starting index, the peak index, and which finger (1–5) was moved. Over 600 trials total.

## How It Works
For every finger movement event, we extract a **1201-sample window** from the brain data:
- 200 ms **before** the movement starts (baseline)
- 1 ms at the starting point
- 1000 ms **after** the movement starts (response)

All trials for the same finger are averaged together. This averaging cancels out random noise and leaves behind the brain's consistent response to that finger's movement — the ERP.

## Files
| File | Description |
|---|---|
| `fingers_erp.py` | Contains the `calc_mean_erp` function |
| `main.py` | Imports and runs the function |
| `events_file_ordered.csv` | Finger movement event data |
| `brain_data_channel_one.csv` | Raw ECoG brain signal |

## How to Run
Make sure you have `numpy`, `pandas`, and `matplotlib` installed, then run:
```
python main.py
```
This will compute the mean ERP for each finger, print the output shape `(5, 1201)`, and display the plot.

## Output
- A **5 × 1201 matrix** (`fingers_erp_mean`) — one row per finger, 1201 time points each.
- A **plot** showing the mean ERP waveform for all 5 fingers aligned to movement onset (t = 0).
