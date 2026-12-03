import logging
import time
from functools import wraps
from fastapi import HTTPException

logger=logging.getLogger("patient_api")

def timer(func):
    @wraps(func)
    def wrapper(*args,**kwargs):
        start=time.perf_counter()
        try:
            return func(*args, **kwargs)
        finally:
            total=time.perf_counter()-start
            logger.info("%s took %.4fs",func.__name__,total)
    return wrapper


def audit(action:str):
    def decorator(func):
        @wraps(func)
        def wrapper(*args,**kwargs):
            user=kwargs.get("current_user")
            username=user.username if user else "anonymous"
            logger.info("%s requested: %s",username,action)
            try:
                result=func(*args, **kwargs)
            except HTTPException as e:
                logger.warning("%s failed: %s (status %s)", username, action, e.status_code)
                raise
            logger.info("%s completed: %s",username,action)
            return result
        return wrapper
    return decorator