import pandas as pd
import string

df = pd.read_csv("support_tickets/sample_support_tickets.csv")


def preprocess(issue, subject):
    issue = "" if pd.isna(issue) else str(issue)
    subject = "" if pd.isna(subject) else str(subject)
    combined_text = issue + " "+ subject
    combined_text = combined_text.replace("\n", " ")
    combined_text = combined_text.translate(str.maketrans("", "", string.punctuation))
    return combined_text.lower().strip()


def preprocess_company(company):
    company = "" if pd.isna(company) else str(company)
    return company
