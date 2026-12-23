"""Настройка журнала Task Tracker."""
import logging
from pathlib import Path


def setup_logging(verbose=False):
    Path("data").mkdir(exist_ok=True)
    console = logging.StreamHandler()
    console.setLevel(logging.DEBUG if verbose else logging.INFO)
    file = logging.FileHandler("data/app.log", mode="a", encoding="utf-8")
    logging.basicConfig(
        level=logging.DEBUG,
        handlers=[console, file],
        format="[%(asctime)s] [%(levelname)s] %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
        force=True,
    )
