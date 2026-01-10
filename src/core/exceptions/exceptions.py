from fastapi import Request, HTTPException
from fastapi.responses import JSONResponse
from fastapi import status


# Handle HTTPException globally
async def http_exception_handler(request: Request, exc: HTTPException):
    """
    Global handler for FastAPI's HTTPException.

    Args:
        request (Request): The incoming HTTP request that caused the exception.
        exc (HTTPException): The HTTPException instance raised by a route or dependency.

    Returns:
        JSONResponse: A structured JSON response containing the error details
                      and a custom message for HTTP-related issues.

    Example:
        If a route raises:
            raise HTTPException(status_code=404, detail="Item not found")
        This handler will return:
            {
                "detail": "Item not found",
                "error": "HTTP Exception occurred"
            }
    """
    return JSONResponse(
        status_code=exc.status_code,
        content={"detail": exc.detail, "error": "HTTP Exception occurred"},
    )


# Handle generic Exception globally
async def generic_exception_handler(request: Request, exc: Exception):
    """
    Global handler for all unhandled Python exceptions.

    Args:
        request (Request): The HTTP request that caused the error.
        exc (Exception): The exception instance that was raised.

    Returns:
        JSONResponse: A generic 500 Internal Server Error response with the exception's message.

    Notes:
        - This catches any non-HTTPException errors, such as ValueError, TypeError, etc.
        - Useful for avoiding crashes and maintaining a consistent error format.
        - In production, you might want to log the exception or hide detailed messages.

    Example:
        If a route raises:
            raise ValueError("Invalid input")
        This handler will return:
            {
                "detail": "Invalid input",
                "error": "Internal Server Error"
            }
    """
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={"detail": str(exc), "error": "Internal Server Error"},
    )
