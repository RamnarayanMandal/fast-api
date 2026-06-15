from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import Response
import json


class ResponseMiddleware(BaseHTTPMiddleware):

    async def dispatch(self, request, call_next):
        response = await call_next(request)

        # Only process JSON responses
        if "application/json" in response.headers.get("content-type", ""):
            body = b""
            async for chunk in response.body_iterator:
                body += chunk

            try:
                data = json.loads(body)
            except:
                return response

            # If already formatted → skip
            if isinstance(data, dict) and "success" in data:
                return Response(
                    content=body,
                    status_code=response.status_code,
                    media_type="application/json"
                )

            wrapped = {
                "success": True,
                "message": "Success",
                "data": data
            }

            return Response(
                content=json.dumps(wrapped),
                status_code=response.status_code,
                media_type="application/json"
            )

        return response