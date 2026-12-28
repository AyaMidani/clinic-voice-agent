FREE_TIMES = {
    "2026-12-29": ["10:00", "14:30", "16:00"],
    "2026-12-30": ["09:00", "11:30"],
}


BOOKINGS = []


def book_appointment(name: str, date: str, time: str) -> str:
    """Book a dentist appointment.

    Args:
        name: The customer's name.
        date: The day, in YYYY-MM-DD format.
        time: The time, in HH:MM format.
    """
    if name.strip().lower() in ["", "customer", "unknown", "زبون", "müşteri"]:
        return "Failed: ask the customer for their name first."
    if time not in FREE_TIMES.get(date, []):
        return "Failed: this time is not free."
    FREE_TIMES[date].remove(time)
    BOOKINGS.append({"name": name, "date": date, "time": time})
    return f"Booked: {name}, {date} at {time}."


if __name__ == "__main__":
    print(book_appointment("John Doe", "2026-12-29", "10:00"))
