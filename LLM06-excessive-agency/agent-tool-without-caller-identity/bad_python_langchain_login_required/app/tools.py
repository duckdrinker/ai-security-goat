from langchain_core.tools import tool

@tool
def get_invoices(customer_id: str) -> list:
    """Return the invoices of a customer."""
    return db.invoices.find(customer_id=customer_id)
