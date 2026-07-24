def upload_resume(file) -> dict[str | None, str]:
    return {
        "filename" : file.filename,
        "status" : "success"
    }