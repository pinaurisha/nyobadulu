import random


def check_router_status():
    """Mengembalikan status router secara acak"""
    return random.choice(["UP", "DOWN"])


def check_switch_status():
    """Mengembalikan status switch secara acak"""
    return random.choice(["UP", "DOWN"])
