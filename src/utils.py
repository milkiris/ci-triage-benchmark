import random


def generate_number() -> int:
    rng = random.Random(42)
    return rng.randint(1, 10)


def classify_status(status: int) -> str:
    match status:
        case 200:
            return "success"
        case 401:
            return "unauthorized"
        case _:
            return "unknown"
