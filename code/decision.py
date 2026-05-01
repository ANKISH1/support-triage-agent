def decide_status(text):
    text = text.lower()
    keywords = ["site is down", "requests failing" , "requests are failing", "none of the pages", "all requests are failing", "stopped working"]

    if any(x in text for x in keywords):
        return "escalated"
    return "replied"