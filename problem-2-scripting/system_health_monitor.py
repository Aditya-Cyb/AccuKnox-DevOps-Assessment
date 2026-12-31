
import psutil
import logging
import argparse
import platform
from pathlib import Path
from datetime import datetime


# ==========================================
# 1. LOGGING CONFIGURATION
# ==========================================

LOG_DIR = Path(__file__).resolve().parent / "logs"
LOG_DIR.mkdir(parents=True, exist_ok=True)

LOG_FILE = LOG_DIR / "system_health.log"

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    handlers=[
        logging.FileHandler(LOG_FILE),
        logging.StreamHandler()
    ]
)


# ==========================================
# 2. COMMAND LINE ARGUMENTS
# ==========================================

def parse_arguments():
    parser = argparse.ArgumentParser(
        description="Linux System Health Monitoring Script"
    )

    parser.add_argument("--cpu", type=float, default=80)
    parser.add_argument("--memory", type=float, default=80)
    parser.add_argument("--disk", type=float, default=85)
    parser.add_argument("--processes", type=int, default=200)

    args = parser.parse_args()

    for name in ("cpu", "memory", "disk"):
        if not 0 <= getattr(args, name) <= 100:
            parser.error(f"{name} threshold must be between 0 and 100")

    if args.processes < 0:
        parser.error("Process threshold cannot be negative")

    return args


# ==========================================
# 3. COLLECT SYSTEM METRICS
# ==========================================

def collect_metrics():
    return {
        "cpu": psutil.cpu_percent(interval=1),
        "memory": psutil.virtual_memory().percent,
        "disk": psutil.disk_usage("/").percent,
        "processes": len(psutil.pids())
    }


# ==========================================
# 4. THRESHOLD CHECKING
# ==========================================

def check_metric(name, value, threshold, unit=""):
    if value > threshold:
        logging.warning(
            f"ALERT: {name} = {value}{unit} | "
            f"Threshold = {threshold}{unit}"
        )
        return True

    logging.info(
        f"NORMAL: {name} = {value}{unit} | "
        f"Threshold = {threshold}{unit}"
    )

    return False


# ==========================================
# 5. RUNNING PROCESS DETAILS
# ==========================================

def show_processes():
    processes = []

    for process in psutil.process_iter(
        ["pid", "name", "memory_percent"]
    ):
        try:
            processes.append(process.info)

        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue

    processes.sort(
        key=lambda p: p.get("memory_percent") or 0,
        reverse=True
    )

    logging.info("Top 5 processes by memory usage:")

    for process in processes[:5]:
        memory = process.get("memory_percent") or 0

        logging.info(
            f"PID: {process['pid']} | "
            f"Name: {process['name']} | "
            f"Memory: {memory:.2f}%"
        )


# ==========================================
# 6. MAIN MONITORING FUNCTION
# ==========================================

def main():
    args = parse_arguments()

    print("=" * 60, flush=True)
    print("       LINUX SYSTEM HEALTH MONITOR", flush=True)
    print("=" * 60, flush=True)

    logging.info(f"Operating System: {platform.system()}")
    logging.info(f"Hostname: {platform.node()}")
    logging.info(f"Monitoring Time: {datetime.now()}")

    try:
        metrics = collect_metrics()

        alerts = [
            check_metric(
                "CPU Usage", metrics["cpu"], args.cpu, "%"
            ),
            check_metric(
                "Memory Usage", metrics["memory"],
                args.memory, "%"
            ),
            check_metric(
                "Disk Usage", metrics["disk"], args.disk, "%"
            ),
            check_metric(
                "Running Processes", metrics["processes"],
                args.processes
            )
        ]

        show_processes()

        if any(alerts):
            logging.warning("SYSTEM STATUS: WARNING")
        else:
            logging.info("SYSTEM STATUS: HEALTHY")

        logging.info(f"Report saved to: {LOG_FILE}")

    except Exception as error:
        logging.exception(f"Monitoring failed: {error}")
        return 1

    return 0


# ==========================================
# 7. ENTRY POINT
# ==========================================

if __name__ == "__main__":
    raise SystemExit(main())
