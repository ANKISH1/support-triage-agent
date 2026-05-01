def classify_request_type(text, company=None):
    text = text.lower()
    company = (company or "").strip().lower()

    invalid_keywords = ["thank you", "thanks", "movie", "actor", "iron man", "delete all files"]
    if any(x in text for x in invalid_keywords):
        return "invalid"
    
    if any(x in text for x in ["site is down", "all requests are failing", "not working", "error", "failed", "crash", "down", "unable", "cannot"]):
        return "bug"
    
    if any(x in text for x in ["feature" ," add", "please add", "would like you to add", "new feature", "improve", "support", "allow"]):
        return "feature_request"

    known_company = company in ["hackerrank", "visa", "claude"]
    relevant_keywords = ["account", "test", "payment", "card", "login", "assessment", "conversation"]
    if not known_company and not any(x in text for x in relevant_keywords):
        return "invalid"

    return "product_issue"

def classify_product_area(text, company = None):
    text = text.lower()
    company = (company or "").strip().lower()

    if company == "hackerrank":
        keywords = ["community", "forum", "discussion"]
        if any(x in text for x in keywords):
            return "community"
        return "screen"
    
    if company == "claude":
        keywords = ["privacy", "data", "incognito", "security"]
        if any(x in text for x in keywords):
            return "privacy"
        return "conversation_management"
        
    if company == "visa":
        return "travel_support"
    
    return "general_support"