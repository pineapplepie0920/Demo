from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse


def build_success_response(msg: str = "Success", data = None) -> JSONResponse:
    content = {
        "code": 200,
        "msg": msg,
        "data": data
    }
    return JSONResponse(content=jsonable_encoder(content))

