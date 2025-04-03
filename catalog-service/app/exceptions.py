from fastapi import HTTPException, status

class DatabaseError(HTTPException):
    def __init__(self, detail: str):
        super().__init__(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, 
                          detail=f"Database error: {detail}")

class ResourceNotFoundError(HTTPException):
    def __init__(self, resource_type: str, resource_id: str):
        super().__init__(status_code=status.HTTP_404_NOT_FOUND, 
                          detail=f"{resource_type} with id {resource_id} not found")

class ValidationError(HTTPException):
    def __init__(self, detail: str):
        super().__init__(status_code=status.HTTP_400_BAD_REQUEST, 
                          detail=f"Validation error: {detail}")

class BusinessLogicError(HTTPException):
    def __init__(self, detail: str):
        super().__init__(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, 
                          detail=f"Business logic error: {detail}")

class ResourceConflictError(HTTPException):
    def __init__(self, detail: str):
        super().__init__(status_code=status.HTTP_409_CONFLICT, 
                          detail=f"Conflict: {detail}")

class ServiceUnavailableError(HTTPException):
    def __init__(self, service: str):
        super().__init__(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, 
                          detail=f"Service unavailable: {service}")