from fastapi import HTTPException, status


class InvalidAuthHeaderException(HTTPException):
    def __init__(self, detail: str = "Invalid auth header"):
        super().__init__(status_code=status.HTTP_401_UNAUTHORIZED, detail=detail)
