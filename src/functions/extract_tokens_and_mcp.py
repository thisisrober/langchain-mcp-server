def extract_tokens_and_mcp(response):
    total_tokens = None
    tool_names_used = []

    for msg in response["messages"]:
        tool_calls = getattr(msg, "tool_calls", [])
        if tool_calls:
            tool_names_used.extend([tc["name"] for tc in tool_calls])

        usage_meta = getattr(msg, "usage_metadata", None)
        if usage_meta and total_tokens is None:
            total_tokens = usage_meta.get("total_tokens")

        resp_meta = getattr(msg, "response_metadata", None)
        if resp_meta and total_tokens is None:
            token_usage = resp_meta.get("token_usage", {})
            total_tokens = token_usage.get("total_tokens")

    mcp_used = ", ".join(tool_names_used) if tool_names_used else "none"
    return total_tokens, mcp_used