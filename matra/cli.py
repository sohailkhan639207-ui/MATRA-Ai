import argparse
from rich import print
from matra.registry import DEPARTMENTS
from matra.config import OPENAI_API_KEY, MODEL_NAME
from matra.db import enqueue, recent_jobs
from matra.graph import matra_graph


def main():
    parser = argparse.ArgumentParser(prog="matra")
    sub = parser.add_subparsers(dest="cmd", required=True)
    sub.add_parser("status")
    run = sub.add_parser("run")
    run.add_argument("--department", choices=[key for key in DEPARTMENTS if key != "command"], required=True)
    run.add_argument("request")
    queue = sub.add_parser("enqueue")
    queue.add_argument("--department", choices=[key for key in DEPARTMENTS if key != "command"], required=True)
    queue.add_argument("request")
    sub.add_parser("jobs")
    args = parser.parse_args()

    if args.cmd == "status":
        print("[bold]MATRA AI 0.2.1[/bold] — LangGraph agent backend")
        print(f"AI provider: {'configured' if OPENAI_API_KEY else 'not configured'} | Model: {MODEL_NAME}")
        for key, value in DEPARTMENTS.items():
            print(f"- {value['label']}: {len(value['agents'])} specialist roles")
    elif args.cmd == "run":
        output = matra_graph.invoke({"department": args.department, "request": args.request})
        print(f"[bold]{args.department}[/bold] — {output['status']}\n{output['result']}")
    elif args.cmd == "enqueue":
        job_id = enqueue(args.department, args.request)
        print(f"Queued job #{job_id}. Start `matra-worker` to process it.")
    elif args.cmd == "jobs":
        for row in recent_jobs():
            print(row)


if __name__ == "__main__":
    main()
