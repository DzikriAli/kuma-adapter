import os
import time
import requests

from dotenv import load_dotenv
from uptime_kuma_api import UptimeKumaApi, MonitorStatus

load_dotenv()

api = None


def connect():
    global api

    if api is None:
        api = UptimeKumaApi(
            os.getenv("KUMA_URL")
        )

        api.login(
            os.getenv("KUMA_USERNAME"),
            os.getenv("KUMA_PASSWORD")
        )

    return api


def get_monitor_status(monitor_id: int):
    kuma = connect()

    status = kuma.get_monitor_status(monitor_id)

    # MonitorStatus adalah enum.
    # Contoh:
    # MonitorStatus.DOWN = 0
    # MonitorStatus.UP = 1
    # Jadi jangan langsung return status.

    if status == MonitorStatus.UP:
        return {
            "monitor_id": monitor_id,
            "status": "ONLINE"
        }

    if status == MonitorStatus.DOWN:
        return {
            "monitor_id": monitor_id,
            "status": "OFFLINE"
        }

    if hasattr(MonitorStatus, "PENDING") and status == MonitorStatus.PENDING:
        return {
            "monitor_id": monitor_id,
            "status": "PENDING"
        }

    return {
        "monitor_id": monitor_id,
        "status": "UNKNOWN",
        "raw_status": str(status)
    }


def get_monitors():
    kuma = UptimeKumaApi(os.getenv("KUMA_URL"))

    try:
        kuma.login(
            os.getenv("KUMA_USERNAME"),
            os.getenv("KUMA_PASSWORD")
        )

        monitors = kuma.get_monitors()

        print("=== MONITORS FROM KUMA ===")
        for monitor in monitors:
            print(
                monitor.get("id"),
                monitor.get("name"),
                monitor.get("url")
            )
        print("==========================")

        return monitors

    finally:
        kuma.disconnect()

def create_monitor(name: str, url: str):
    kuma = connect()

    data = kuma._build_monitor_data(
        type="http",
        name=name,
        url=url,
    )

    # Uptime Kuma 2.5.0 membutuhkan conditions
    data["conditions"] = "[]"

    from uptime_kuma_api.api import (
        _convert_monitor_input,
        _check_arguments_monitor,
        Event,
    )

    _convert_monitor_input(data)
    _check_arguments_monitor(data)

    print("=== MONITOR DATA ===")
    print(data)
    print("====================")

    with kuma.wait_for_event(Event.MONITOR_LIST):
        return kuma._call("add", data)


def check_url_with_retry(
    url: str,
    retry_count: int = 2,
    timeout: int = 3000
):
    """
    Mengecek URL dengan retry.

    timeout dalam milliseconds.
    """

    timeout_seconds = timeout / 1000

    attempts = 0
    had_failure = False
    last_error = None

    while attempts <= retry_count:
        attempts += 1

        start_time = time.perf_counter()

        try:
            response = requests.get(
                url,
                timeout=timeout_seconds,
                allow_redirects=True
            )

            response_time = round(
                (time.perf_counter() - start_time) * 1000,
                2
            )

            if 200 <= response.status_code < 400:

                if not had_failure:
                    return {
                        "status": "ONLINE",
                        "http_status": response.status_code,
                        "attempts": attempts,
                        "response_time": response_time,
                    }

                return {
                    "status": "WARNING",
                    "http_status": response.status_code,
                    "attempts": attempts,
                    "response_time": response_time,
                    "message": "Aplikasi berhasil setelah retry."
                }

            had_failure = True

            last_error = (
                f"HTTP status {response.status_code}"
            )

        except requests.RequestException as error:
            had_failure = True
            last_error = str(error)

    return {
        "status": "OFFLINE",
        "http_status": None,
        "attempts": attempts,
        "response_time": None,
        "error": last_error,
    }