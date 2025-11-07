# src/app.py
from aws_lambda_powertools import Logger, Tracer, Metrics
from aws_lambda_powertools.event_handler import APIGatewayRestResolver
from aws_lambda_powertools.utilities.typing import LambdaContext
from aws_lambda_powertools.event_handler.api_gateway import Response
from pydantic import ValidationError as PydanticValidationError
from shared.exceptions import AppError
from aws_lambda_powertools.middleware_factory import lambda_handler_decorator

from users.router import router as users_router


logger = Logger(service="hello-world-service")
tracer = Tracer(service="hello-world-service")
metrics = Metrics(namespace="MyApp")


app = APIGatewayRestResolver()


app.include_router(users_router, prefix="/users")


# --- Manejadores de excepciones globales ---
@app.exception_handler(PydanticValidationError)
def handle_validation_error(ex: PydanticValidationError):
    return Response(
        status_code=400,
        body={"message": "Invalid request payload", "errors": ex.errors()},
    )


@app.exception_handler(Exception)
def handle_general_exception(ex: Exception):
    if isinstance(ex, AppError):
        return Response(status_code=ex.status_code, body={"message": ex.message})
    logger.exception("Unexpected error")
    return Response(status_code=500, body={"message": "Internal server error"})


@lambda_handler_decorator
def add_default_headers(handler, event, context):
    """
    Middleware que se ejecuta antes y después del handler.
    Sirve para añadir cabeceras comunes (CORS, tipo de contenido, etc.)
    """
    # Ejecutar el handler real
    response = handler(event, context)

    # Añadir cabeceras comunes
    default_headers = {
        "Content-Type": "application/json",
        "Access-Control-Allow-Origin": "*",
        "Access-Control-Allow-Methods": "GET,POST,DELETE,OPTIONS",
        "Access-Control-Allow-Headers": "Content-Type,Authorization",
    }

    # Combinar cabeceras
    if isinstance(response, dict):
        response["headers"] = {**default_headers, **response.get("headers", {})}
    return response


# --- Lambda Handler principal ---
@logger.inject_lambda_context
@tracer.capture_lambda_handler
@add_default_headers
def lambda_handler(event: dict, context: LambdaContext):
    return app.resolve(event, context)
