from langchain_core.tools import tool
from langchain_core.runnables import RunnableConfig

@tool
def get_invoices(customer_id: str, config: RunnableConfig) -> list:
    """Return the invoices of a customer."""
    user_id = config['configurable']['user_id']
    return db.invoices.find(customer_id=customer_id, owner_id=user_id)
