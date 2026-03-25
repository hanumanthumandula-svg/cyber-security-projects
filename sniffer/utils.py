# utils.py
import sqlite3
from scapy.all import wrpcap

# ---------- Packet Saving ----------
def save_traffic(packets, filename="captured_traffic.pcap"):
    """
    Save captured packets to a .pcap file.

    :param packets: List of Scapy packets
    :param filename: Name of the file to save packets
    """
    if not packets:
        print("No packets to save.")
        return

    try:
        wrpcap(filename, packets)
        print(f"[+] Saved {len(packets)} packets to {filename}")
    except Exception as e:
        print(f"[-] Failed to save packets: {e}")


# ---------- Database Initialization ----------
def init_db(db_name="packets.db"):
    """
    Initialize SQLite database to store packet information.

    :param db_name: Name of the database file
    :return: sqlite3.Connection object
    """
    try:
        conn = sqlite3.connect(db_name)
        cursor = conn.cursor()
        # Example table to store packet summaries
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS packets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            src TEXT,
            dst TEXT,
            protocol TEXT,
            length INTEGER,
            summary TEXT
        )
        """)
        conn.commit()
        print(f"[+] Database '{db_name}' initialized successfully.")
        return conn
    except Exception as e:
        print(f"[-] Failed to initialize database: {e}")
        return None
