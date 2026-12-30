def count_errors(statuses: list[str]) -> int:
    count = 0
    for status in statuses:
        print("turn:", status)
        if status == "error":
            count = count + 1
    return count

print(count_errors(["ok", "error", "ok", "error"]))