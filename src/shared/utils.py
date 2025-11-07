# shared/utils.py
from aws_lambda_powertools.event_handler.api_gateway import Response


class JsonResponse(Response):
    def __init__(self, status_code=200, body=None):
        super().__init__(
            body=body,
            status_code=status_code,
            content_type="application/json",
        )
