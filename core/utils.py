def success_response(data, message="Success", status_code=200):
    return {
        "status": "success",
        "message": message,
        "data": data
    }

def error_response(message="Something went wrong", status_code=400):
    return {
        "status": "error",
        "message": message,
        "data": None
    }