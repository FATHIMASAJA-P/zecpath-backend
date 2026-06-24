def success_response(data, message="Success"):
    return {
        "status": "success",
        "message": message,
        "data": data
    }

def error_response(message="Something went wrong"):
    return {
        "status": "error",
        "message": message,
        "data": None
    }