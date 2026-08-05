from datetime import datetime

IST_OFFSET = 5.5


def now_ist():
    utc = datetime.utcnow()
    return utc.timestamp() + (IST_OFFSET * 3600)


def current_datetime():
    return datetime.fromtimestamp(now_ist())


def get_current_time():
    return current_datetime().strftime("%I:%M %p")


def get_current_date():
    return current_datetime().strftime("%d %B %Y")


def get_current_day():
    return current_datetime().strftime("%A")