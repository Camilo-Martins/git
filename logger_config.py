# logger_config.py
import logging

logging.basicConfig(
    filename="actividad.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)
