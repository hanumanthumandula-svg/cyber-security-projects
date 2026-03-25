# main.py
from utils import generate_report, plot_data
import pandas as pd

# Step 2a: Prepare your log data
# Replace this with your actual log data later
log_data = [
    {"time": "10:00", "requests": 5},
    {"time": "11:00", "requests": 8},
    {"time": "12:00", "requests": 3},
]

# Convert to DataFrame (optional but recommended)
df = pd.DataFrame(log_data)

# Step 2b: Generate CSV report
generate_report(df, report_file="log_report.csv")

# Step 2c: Plot data
plot_data(df, x_column="time", y_column="requests", plot_file="log_plot.png")
