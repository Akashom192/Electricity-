import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    filename='app.log'
)

logger = logging.getLogger(__name__)

def log_prediction(prediction):
    logger.info(f"Prediction made: {prediction}")

if __name__ == '__main__':
    log_prediction(42)