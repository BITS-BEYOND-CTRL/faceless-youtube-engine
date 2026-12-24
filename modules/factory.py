"""Module: factory. BYOK, retries with exponential backoff, structured logging."""
import time, logging
log=logging.getLogger("factory")
def retry(fn,tries=3):
    for i in range(tries):
        try: return fn()
        except Exception as e:
            log.warning("%s attempt %s: %s","factory",i+1,e); time.sleep(2**i)
    raise RuntimeError("factory failed after retries")
