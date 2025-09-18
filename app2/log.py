import datetime
import os
import sys
from loguru import logger


class Rotator:
    def __init__(self, *, size, at):
        try:
            now = datetime.datetime.now()

            self._size_limit = size
            self._time_limit = now.replace(hour=at.hour, minute=at.minute, second=at.second)

            if now >= self._time_limit:
                self._time_limit += datetime.timedelta(days=1)
        except Exception as e:
            logger.error(f"Error initializing Rotator: {e}")
            raise 

    def should_rotate(self, message, file):
        try:
            file.seek(0, 2)
            if file.tell() + len(message) > self._size_limit:
                return True
            excess = message.record["time"].timestamp() - self._time_limit.timestamp()
            if excess >= 0:
                elapsed_days = datetime.timedelta(seconds=excess).days
                self._time_limit += datetime.timedelta(days=elapsed_days + 1)
                return True
            return False
        except Exception as e:
            logger.error(f"Error during rotation check: {e}")
            return False


def setup_logging(directory:str, size_in_mb:int, file_name:str):
    try:
        log_dir = os.path.join(directory, ".log")
        os.makedirs(log_dir, exist_ok=True)  
    except Exception as e:
        logger.error(f"Error creating log directory at {directory}: {e}")
        return  

    try:
        log_file = os.path.join(log_dir, file_name)
        log_rotation_size = size_in_mb * 1024 * 1024 
        log_rotation_time = datetime.time(0, 0, 0) 
        rotator = Rotator(size=log_rotation_size, at=log_rotation_time)
    except Exception as e:
        logger.error(f"Error setting up log rotation: {e}")
        return 

    try:
        log_format = (
            "<green>{time:YYYY-MM-DD HH:mm:ss}</green> | "
            "<level>{level}</level> | "
            "<cyan>{file}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> | "
            "<level>{message}</level> | "
        )
        logger.remove()
        logger.add(sys.stdout, level="DEBUG", format=log_format)
        logger.add(
            log_file, rotation=rotator.should_rotate, level="DEBUG", format=log_format
        )
    except Exception as e:
        logger.error(f"Error setting up loggers: {e}")
        return
