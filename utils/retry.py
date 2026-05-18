import time
import logging

logger = logging.getLogger(__name__)

def with_retry(fn, retries=3, delay=2, label="action"):
    last_exception = Exception("unknown error")

    for attempt in range(1, retries + 1):
        try:
            logger.info(f"[{label}] Attempt {attempt}/{retries}")
            result = fn()
            logger.info(f"[{label}] Succeeded on attempt {attempt}")
            return result
        
        except Exception as e:
            last_exception = e
            logger.warning(f"[{label}] Attempt {attempt} failed {e}")
            if attempt < retries:
                logger.info(f"[{label}] Retrying in {delay}s...")
                time.sleep(delay)

    logger.error(f"[{label}] All {retries} attempts failed.")
    raise last_exception