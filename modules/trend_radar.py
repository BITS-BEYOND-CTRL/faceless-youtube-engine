"""Module: trend_radar. BYOK, retries with exponential backoff, structured logging."""
import time, logging
log=logging.getLogger("trend_radar")
def retry(fn,tries=3):
    for i in range(tries):
        try: return fn()
        except Exception as e:
            log.warning("%s attempt %s: %s","trend_radar",i+1,e); time.sleep(2**i)
    raise RuntimeError("trend_radar failed after retries")
