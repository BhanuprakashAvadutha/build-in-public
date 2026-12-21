def size_check(tokens: int) -> str:
    if tokens > 1000:
        return "too long"
    return "ok"