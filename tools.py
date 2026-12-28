FREE_TIMES = {
    "2026-12-29": ["10:00", "14:30", "16:00"],
    "2026-12-30": ["09:00", "11:30"],
}


def check_free_times(date: str) -> list[str]:
    """Get the free dentist appointment times for one day.

    Args:
        date: The day, in YYYY-MM-DD format.
    """
    return FREE_TIMES.get(date, [])


if __name__ == "__main__":
    print(check_free_times("2026-12-29"))
