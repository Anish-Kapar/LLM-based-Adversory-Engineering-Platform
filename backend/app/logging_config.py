import logging


def setup_logging():
    """
    Called once at app startup. Every module then just does
    `logger = logging.getLogger(__name__)` and gets this same format for free -
    no need to configure logging separately in agents, orchestrator, etc.
    """
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
    )
