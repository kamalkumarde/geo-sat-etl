from orchestration.airflow.plugins.logging_utils import get_logger
import logging
#logger = get_logger()
logger = logging.getLogger(__name__)
def clean_record(record: dict) -> dict:
    try:
        record['latitude'] = float(record.get('latitude', 0))
        record['longitude'] = float(record.get('longitude', 0))
        record['sensor_reading'] = float(record.get('sensor_reading', 0))
        logger.info(f"Processed record ID {record.get('id')}")
        return record
    except Exception as e:
        logger.error(f"Error processing record {record.get('id')}: {e}")
        return None
