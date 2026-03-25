# utils.py
import pandas as pd
import matplotlib.pyplot as plt

def generate_report(log_data, report_file="log_report.csv"):
    """
    Generate CSV report from log data.
    Accepts list of dicts or pandas DataFrame
    """
    # If it's a list, convert to DataFrame
    if isinstance(log_data, list):
        df = pd.DataFrame(log_data)
    else:
        df = log_data

    if df.empty:
        print("No log data to generate report.")
        return

    df.to_csv(report_file, index=False)
    print(f"[+] Report saved to {report_file}")


def plot_data(log_data, x_column, y_column, plot_file="log_plot.png"):
    """
    Plot log data and save as an image.
    Accepts list of dicts or pandas DataFrame
    """
    # Convert list to DataFrame if needed
    if isinstance(log_data, list):
        df = pd.DataFrame(log_data)
    else:
        df = log_data

    if df.empty:
        print("No log data to plot.")
        return

    if x_column not in df.columns or y_column not in df.columns:
        print(f"Columns {x_column} or {y_column} not found in data.")
        return

    plt.figure(figsize=(10,6))
    plt.plot(df[x_column], df[y_column], marker='o')
    plt.xlabel(x_column)
    plt.ylabel(y_column)
    plt.title(f"{y_column} vs {x_column}")
    plt.grid(True)
    plt.savefig(plot_file)
    plt.close()
    print(f"[+] Plot saved to {plot_file}")
