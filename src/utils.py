import random


def generate_number() -> int:
    return random.randint(1, 3)


def classify_status(status: int) -> str:
    match status:
        case 200:
            return "success"
        case 401:
            return "unauthorized"
        case _:
            return "unknown"
