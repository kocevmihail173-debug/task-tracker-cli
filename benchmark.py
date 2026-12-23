"""Сравнение режимов без чтения файлов и вывода на экран."""
import cProfile
import logging
import pstats
from argparse import Namespace
from pathlib import Path
from timeit import timeit

from main import load_data, mode_process, mode_analyze, mode_stats
from task_tracker.factories import create_priority_filter


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    data = load_data(Path("data/input.json"))
    args = Namespace(min_priority=3, status=None, days_left=None, verbose=False)
    by_priority = create_priority_filter(3)
    modes = [mode_process, mode_analyze, mode_stats]

    seconds = timeit(lambda: by_priority(data), number=1000)
    logging.info("1000 вызовов фильтра: %.6f с", seconds)
    for mode in modes:
        logging.disable(logging.INFO)
        seconds = timeit(lambda: mode(data, args), number=1000)
        logging.disable(logging.NOTSET)
        logging.info("%s: %.6f с за 1000 вызовов", mode.__name__, seconds)

    logging.disable(logging.INFO)
    profile = cProfile.Profile()
    profile.enable()
    for _ in range(1000):
        for mode in modes:
            mode(data, args)
    profile.disable()
    logging.disable(logging.NOTSET)
    pstats.Stats(profile).strip_dirs().sort_stats("cumulative").print_stats(5)
