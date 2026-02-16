import time
import numpy as np
import matplotlib.pyplot as plt
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Image
import os
 


# ----------------------
# Simulated I/O functions
# ----------------------

def fetch_user_stats():
    print("Fetching user stats...")
    time.sleep(2)
    print("Fetching user ended...")
    return {"users": 1500}


def fetch_sales_data():
    print("Fetching sales data started...")
    time.sleep(3)
    print("Fetching sales data ended...")
    return {"sales": 12000}


def fetch_notifications():
    print("Fetching notifications started...")
    time.sleep(1)
    print("Fetching notifications ended...")
    return {"notifications": 20}


def fetch_audit_logs():
    print("Fetching audit logs...")
    time.sleep(2)
    return {"audit_logs": 50}


# ----------------------
# CPU-bound PDF task
# ----------------------

def generate_heavy_pdf(report_name="heavy_report.pdf"):
    print("PDF generation started (CPU heavy)...")

    start = time.time()
    images = []

    for i in range(10):   # reduced for faster demo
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

    end = time.time()
    print(f"PDF generated in {end-start:.2f} sec")


# ----------------------
# Sequential dashboard
# ----------------------

def sequential_dashboard():
    start_time = time.time()

    user_stats = fetch_user_stats()
    sales_data = fetch_sales_data()
    notifications = fetch_notifications()

    dashboard_data = {
        "users": user_stats,
        "sales": sales_data,
        "notifications": notifications
    }

    # ✅ FIXED: run CPU heavy task
    generate_heavy_pdf()

    audit_logs = fetch_audit_logs()
    dashboard_data["audit_logs"] = audit_logs

    end_time = time.time()

    print("\nDashboard Data:", dashboard_data)
    print(f"\nSequential execution took: {end_time - start_time:.2f} seconds")


# ----------------------

if __name__ == "__main__":
    sequential_dashboard()
