import pandas as pd

from preprocess import preprocess, preprocess_company
from classification import classify_product_area, classify_request_type
from decision import decide_status
from retriever import get_best_doc, load_docs_by_company

df = pd.read_csv("support_tickets/support_tickets.csv")

outputs = []

for _, row in df.iterrows():
    issue = row.get("Issue", "")
    subject = row.get("Subject", "")
    company = row.get("Company", "")

    text = preprocess(issue, subject)
    company = preprocess_company(company)

    request_type = classify_request_type(text, company)
    product_area = classify_product_area(text, company)
    status = decide_status(text)

    docs = load_docs_by_company(company)
    best_doc = get_best_doc(text, docs)

    if status == "escalated":
        response = "This issue requires further investigation and has been escalated to the support team"

    else:
        if best_doc:
            response = best_doc.split("\n\n")[0][:400]
        else:
            response = "Sorry there was no relevant information on this topic"    

    justification = (
    f"Detected as {request_type}. "
    f"Matched with {product_area} documentation based on keywords and topic alignment."
    
    )
    outputs.append({
        "status": status,
        "product_area": product_area,
        "response": response,
        "justification": justification,
        "request_type": request_type
    })

output_df = pd.DataFrame(outputs)
output_df.to_csv("support_tickets/output.csv", index=False)

print("Output Generated Successfully")