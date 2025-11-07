# src/users/router.py
from aws_lambda_powertools import Logger
from aws_lambda_powertools.event_handler import APIGatewayRestResolver
from aws_lambda_powertools.event_handler.router import APIGatewayRouter
from .service import UserService
from shared.db import get_db
from .schemas import CreateUserRequest
from aws_lambda_powertools.event_handler.api_gateway import Response
from shared.utils import JsonResponse

logger = Logger()
router = APIGatewayRouter()


@router.get("")
def list_users():
    with get_db() as db:
        service = UserService(db)
        users = service.list_users()
        data = {
            "users": [{"id": u.id, "name": u.name, "email": u.email} for u in users]
        }
        return JsonResponse(200, body=data)


@router.post("")
def create_user():
    body = router.current_event.json_body
    request = CreateUserRequest(**body)
    with get_db() as db:
        service = UserService(db)
        user = service.create_user(request.name, request.email)
    return Response(
        status_code=201,
        body={"id": user.id, "name": user.name, "email": user.email},
    )
