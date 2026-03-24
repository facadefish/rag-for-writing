from backend.model_hub.services.usage_metering import usage_meter


class MetricsRepository:
    def record(self, provider: str, model: str, content: str) -> None:
        usage_meter.record(f"{provider}:{model}", content)

    def list_usage(self) -> list[dict[str, str | int]]:
        return [{"model": metric.model, "calls": metric.calls, "tokens": metric.tokens} for metric in usage_meter.snapshot()]


metrics_repository = MetricsRepository()
