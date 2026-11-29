import functools


def retry(times):
    """Run a flaky test up to `times` times before reporting a failure."""
    def decorate(test):
        @functools.wraps(test)
        def wrapper(*args, **kwargs):
            for attempt in range(times):
                try:
                    return test(*args, **kwargs)
                except AssertionError:
                    if attempt == times - 1:
                        raise
        return wrapper
    return decorate
