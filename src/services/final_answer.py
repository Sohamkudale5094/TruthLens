def final_answer_str(data: dict):
    return "\n\n".join(v for k, v in data.items()
        if k.startswith("answer") and v
        )