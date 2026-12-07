import time
from rich import print
from matra.config import POLL_SECONDS
from matra.db import next_job, finish
from matra.graph import matra_graph


def run_once():
    job = next_job()
    if not job:
        return False
    job_id, department, request = job
    try:
        output = matra_graph.invoke({"department": department, "request": request})
        status, result = output["status"], output["result"]
    except Exception as exc:
        status, result = "error", f"Worker error: {type(exc).__name__}: {exc}"
    finish(job_id, status, result)
    print(f"[bold]MATRA job #{job_id}[/bold] {department}: {status}")
    return True


def main():
    print("[bold]MATRA AI worker started[/bold]")
    print(f"Polling every {POLL_SECONDS} seconds. Ctrl+C to stop.")
    while True:
        try:
            had_job = run_once()
            if not had_job:
                time.sleep(POLL_SECONDS)
        except KeyboardInterrupt:
            print("Worker stopped.")
            break
        except Exception as exc:
            print(f"[red]Worker error:[/red] {type(exc).__name__}: {exc}")
            time.sleep(POLL_SECONDS)


if __name__ == "__main__":
    main()
