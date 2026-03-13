import logging
import os
from config.settings import LOG_LEVEL, LOG_FILE

# Create logs directory if not exists
os.makedirs(os.path.dirname(LOG_FILE), exist_ok=True)

def get_logger(logger_name):
    """
    Initialize and return a logger instance
    
    Args:
        logger_name: Name of the logger
        
    Returns:
        logger object
    """
    logger = logging.getLogger(logger_name)
    logger.setLevel(LOG_LEVEL)
    
    # Create handlers
    file_handler = logging.FileHandler(LOG_FILE)
    console_handler = logging.StreamHandler()
    
    # Create formatter
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    
    # Add formatter to handlers
    file_handler.setFormatter(formatter)
    console_handler.setFormatter(formatter)
    
    # Add handlers to logger
    if not logger.handlers:
        logger.addHandler(file_handler)
        logger.addHandler(console_handler)
    
    return logger
