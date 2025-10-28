import logging, os
# Remove the old global LOG_FILE definition here

# The function now takes log_file_path as an argument
def get_logger(log_file_path, name="geo_sat_etl"):
    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)
    if not logger.handlers:
        # Use the passed argument 'log_file_path' instead of the undefined 'LOG_FILE'
        fh = logging.FileHandler(log_file_path) 
        fh.setLevel(logging.INFO)
        ch = logging.StreamHandler()
        ch.setLevel(logging.INFO)
        formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
        fh.setFormatter(formatter)
        ch.setFormatter(formatter)
        logger.addHandler(fh)
        logger.addHandler(ch)
    return logger