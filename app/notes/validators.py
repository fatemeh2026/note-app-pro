def validater_note(data):
    title=data.get("title")
    content=data.get("content")

    if not title:
        return "title is required"
    if not content:
        return "content is required"
    
    return None