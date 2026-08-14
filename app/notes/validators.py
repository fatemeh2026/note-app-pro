from flask import request

def validater_note(title, content):
    title=request.form.get("title")
    content=request.form.get("content")

    if not title:
        return "title is required"
    if not content:
        return "content is required"
    
    return None

ALLOW_EXTENSIONS={"png", "jpg", "jpeg", "webp", "pdf"}
def allow_file(filename):
    return (
        "." in filename
        and filename.rsplit(".", 1)
        [1].lower() in ALLOW_EXTENSIONS
    )