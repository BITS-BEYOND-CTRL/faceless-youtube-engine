"""Module: qa_gate. BYOK, retries with exponential backoff, structured logging."""
import time, logging
log=logging.getLogger("qa_gate")
def retry(fn,tries=3):
    for i in range(tries):
        try: return fn()
        except Exception as e:
            log.warning("%s attempt %s: %s","qa_gate",i+1,e); time.sleep(2**i)
    raise RuntimeError("qa_gate failed after retries")
