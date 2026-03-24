from backend.model_hub.models import GenerateRequest, GenerateResponse
from backend.model_hub.routing.service.model_routing_service import model_routing_service


class ModelRoutingController:
    def generate(self, payload: GenerateRequest) -> GenerateResponse:
        result = model_routing_service.generate(
            task_type=payload.task_type,
            prompt=payload.prompt,
            context=payload.context,
        )
        return GenerateResponse(
            provider=result.provider,
            model=result.model,
            content=result.content,
            cached=result.cached,
            quality_score=result.quality_score,
        )

    def usage(self) -> list[dict[str, str | int]]:
        return model_routing_service.usage()


model_routing_controller = ModelRoutingController()
