import time
import numpy as np
import matplotlib.pyplot as plt
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Image
import os
import threading
from multiprocessing import Process


# ----------------------
# Shared data store
# ----------------------
dashboard_data = {}


# ----------------------
# I/O functions (threads)
# ----------------------

def fetch_user_stats():
    print("Fetching user stats started...")
    time.sleep(2)
    print("Fetching user stats ended...")
    dashboard_data["users"] = {"users": 1500}


def fetch_sales_data():
    print("Fetching sales data started...")
    time.sleep(3)
    print("Fetching sales data ended...")
    dashboard_data["sales"] = {"sales": 12000}


def fetch_notifications():
    print("Fetching notifications started...")
    time.sleep(1)
    print("Fetching notifications ended...")
    dashboard_data["notifications"] = {"notifications": 20}


def fetch_audit_logs():
    print("Fetching audit logs started...")
    time.sleep(2)
    print("Fetching audit logs ended...")
    dashboard_data["audit_logs"] = {"audit_logs": 50}


# ----------------------
# CPU-bound (process)
# ----------------------

def generate_heavy_pdf(report_name="heavy_report.pdf"):
    print("PDF generation started (CPU heavy)...")

    start = time.time()
    images = []

    for i in range(10):
        data = np.random.randn(500_000)
        hist, bins = np.histogram(data, bins=100)

        plt.figure()
        plt.plot(bins[:-1], hist)
        filename = f"chart_{i}.png"
        plt.savefig(filename)
        plt.close()

        images.append(filename)

    doc = SimpleDocTemplate(report_name, pagesize=letter)
    elements = [Image(img, width=500, height=300) for img in images]
    doc.build(elements)

    for img in images:
        os.remove(img)

    print(f"PDF generated in {round(time.time()-start,2)} sec")


# ----------------------
# Parallel dashboard
# ----------------------

def parallel_dashboard():

    start = time.time()

    # -------- THREADS (I/O) --------
    t1 = threading.Thread(target=fetch_user_stats)
    t2 = threading.Thread(target=fetch_sales_data)
    t3 = threading.Thread(target=fetch_notifications)
    

    t1.start()
    t2.start()
    t3.start()
    
    t1.join()
    t2.join()
    t3.join()
    

    # -------- PROCESS (CPU) --------
    p = Process(target=generate_heavy_pdf)
    p.start()

    

    t4 = threading.Thread(target=fetch_audit_logs)
    t4.start()
    t4.join()
    p.join()
    print("\nDashboard Data:", dashboard_data)
    print("Parallel execution took:", round(time.time() - start, 2), "sec")


# ----------------------

if __name__ == "__main__":
    parallel_dashboard()
