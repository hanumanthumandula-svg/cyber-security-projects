import datetime

def log_data(data):
    with open("logs/scan.log", "a") as f:
        f.write(f"{datetime.datetime.now()} - {data}\n")
