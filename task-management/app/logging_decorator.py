def log_request_response(func):

    def wrapper(*args, **kwargs):
        print("Before function execution ==> ",args)

        result = func(*args, **kwargs)

        print("After function execution == > ",args)

        return result

    return wrapper