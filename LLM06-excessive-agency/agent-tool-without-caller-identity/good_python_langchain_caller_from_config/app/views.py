from langgraph.prebuilt import create_react_agent
from .tools import get_invoices

@login_required
def chat(request):
    agent = create_react_agent(model, tools=[get_invoices])
    return agent.invoke({"messages": [request.POST["q"]]}, config={'configurable': {'user_id': request.user.id}})
