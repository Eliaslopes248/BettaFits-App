import logging

logger = logging.getLogger(__name__)

logging.basicConfig(filename="my.log", level=logging.INFO)

logger.info("testing")