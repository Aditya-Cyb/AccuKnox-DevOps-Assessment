
import requests
import logging
import argparse
import time
from pathlib import Path
from urllib.parse import urlparse


# ==========================================
# 1. LOGGING CONFIGURATION
# ==========================================

LOG_DIR = Path(__file__).resolve().parent / "logs"
LOG_DIR.mkdir(parents=True, exist_ok=True)

LOG_FILE = LOG_DIR / "application_health.log"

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
        description="Application Health Checker"
    )

    parser.add_argument(
        "--url",
        required=True,
        help="Application URL to monitor"
    )

    parser.add_argument(
        "--timeout",
        type=float,
        default=10,
        help="Request timeout in seconds"
    )

    parser.add_argument(
        "--ca-cert",
        help="Path to a trusted CA certificate"
    )

    args = parser.parse_args()

    if args.timeout <= 0:
        parser.error("Timeout must be greater than zero")

    parsed_url = urlparse(args.url)

    if parsed_url.scheme not in ("http", "https") or not parsed_url.hostname:
        parser.error("Provide a valid HTTP or HTTPS URL")

    return args


# ==========================================
# 3. APPLICATION HEALTH CHECK
# ==========================================

def check_application(url, timeout, ca_cert=None):

    logging.info(f"Checking application: {url}")
    logging.info(f"Request timeout: {timeout} seconds")

    start_time = time.perf_counter()

    try:
        response = requests.get(
            url,
            timeout=timeout,
            verify=ca_cert or True
        )

        response_time = (
            time.perf_counter() - start_time
        ) * 1000

        logging.info(
            f"HTTP Status Code: {response.status_code}"
        )

        logging.info(
            f"Response Time: {response_time:.2f} ms"
        )

        if 200 <= response.status_code < 300:
            logging.info("APPLICATION STATUS: UP")
            return True

        logging.error("APPLICATION STATUS: DOWN")
        logging.error(
            f"Unexpected HTTP response: {response.status_code}"
        )

    except requests.exceptions.Timeout:
        logging.error("APPLICATION STATUS: DOWN")
        logging.error("Reason: Request timed out")

    except requests.exceptions.SSLError as error:
        logging.error("APPLICATION STATUS: DOWN")
        logging.error(f"Reason: TLS verification failed: {error}")

    except requests.exceptions.ConnectionError:
        logging.error("APPLICATION STATUS: DOWN")
        logging.error("Reason: Connection failed")

    except requests.exceptions.RequestException as error:
        logging.error("APPLICATION STATUS: DOWN")
        logging.error(f"Reason: {error}")

    except OSError as error:
        logging.error(f"Health check configuration error: {error}")

    return False


# ==========================================
# 4. MAIN FUNCTION
# ==========================================

def main():

    args = parse_arguments()

    print("=" * 60, flush=True)
    print("       APPLICATION HEALTH CHECKER", flush=True)
    print("=" * 60, flush=True)

    is_healthy = check_application(
        args.url,
        args.timeout,
        args.ca_cert
    )

    logging.info(f"Report saved to: {LOG_FILE}")

    return 0 if is_healthy else 1


# ==========================================
# 5. ENTRY POINT
# ==========================================

if __name__ == "__main__":
    raise SystemExit(main())
