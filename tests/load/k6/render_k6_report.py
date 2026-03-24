import json
from pathlib import Path


def main() -> None:
    summary_path = Path("tests/load/k6/model-routing-summary.json")
    output_path = Path("tests/load/k6/model-routing-summary.md")
    data = json.loads(summary_path.read_text(encoding="utf-8"))
    metrics = data.get("metrics", {})
    duration = metrics.get("http_req_duration", {})
    failed = metrics.get("http_req_failed", {})
    reqs = metrics.get("http_reqs", {})
    lines = [
        "# Model Routing Benchmark Report",
        "",
        f"- Requests: {reqs.get('count', 0)}",
        f"- Failure Rate: {failed.get('rate', 0)}",
        f"- p95 Latency(ms): {duration.get('p(95)', 0)}",
        f"- Avg Latency(ms): {duration.get('avg', 0)}",
        "",
    ]
    output_path.write_text("\n".join(lines), encoding="utf-8")


if __name__ == "__main__":
    main()
