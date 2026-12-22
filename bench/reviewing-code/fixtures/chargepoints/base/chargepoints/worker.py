import logging
import time
from typing import Callable

from .provider import Timeout

ATTEMPTS = 5
WAIT_SECONDS = 30

log = logging.getLogger(__name__)


def run(job: Callable[[], None], sleep: Callable[[float], None] = time.sleep) -> bool:
    """Runs a job, again after a pause when the provider times out. False when every try did."""
    for attempt in range(1, ATTEMPTS + 1):
        try:
            job()
            return True
        except Timeout:
            log.warning("provider timed out, try %d of %d", attempt, ATTEMPTS)
            if attempt < ATTEMPTS:
                sleep(WAIT_SECONDS)
    return False
