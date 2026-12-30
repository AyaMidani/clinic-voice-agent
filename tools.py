from datetime import date, timedelta

today = date.today()
FREE_TIMES = {
    str(today + timedelta(days=1)): ["10:00", "14:30", "16:00"],
    str(today + timedelta(days=2)): ["09:00", "11:30"],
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


def cancel_appointment(name: str, date: str, time: str) -> str:
    """Cancel a dentist appointment.

    Args:
        name: The customer's name.
        date: The day, in YYYY-MM-DD format.
        time: The time, in HH:MM format.
    """
    for booking in BOOKINGS:
        same_name = booking["name"].lower() == name.strip().lower()
        if same_name and booking["date"] == date and booking["time"] == time:
            BOOKINGS.remove(booking)  # منشيل الحجز
            FREE_TIMES[date].append(time)  # الوقت رجع فاضي
            FREE_TIMES[date].sort()  # منرتّب الأوقات
            return f"Cancelled: {name}, {date} at {time}."
    return "Failed: no booking found."  # خلصت الـ loop وما لقيناه


if __name__ == "__main__":
    print(book_appointment("John Doe", "2026-12-29", "10:00"))
    print(book_appointment("Sara", "2026-12-30", "09:00"))
    print(cancel_appointment("Sara", "2026-12-30", "09:00"))
    print(cancel_appointment("Sara", "2026-12-30", "09:00"))
