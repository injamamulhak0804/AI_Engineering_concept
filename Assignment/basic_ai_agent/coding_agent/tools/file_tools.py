from pathlib import Path

def create_file(filename: str, content: str)-> str:
    path = Path(filename)
    path.write_text(content, encoding='utf-8')
    return f"{filename} created successfully"

def read_file(filename: str)-> str:
    path = Path(filename)
    return path.read_text(encoding="utf-8")

def delete_file(filename: str)-> str:
    path = Path(filename)
    path.unlink(missing_ok=True)
    return "File is successfully deleted"

def rename_file(old_name: str, new_name: str) -> str:
    path = Path(old_name)
    new_path = Path(new_name)
    path.rename(new_path)

    return f"{old_name} renamed to {new_name} successfully"


create_file("sample.txt", "Hello AI Engineering!")

print(read_file("sample.txt"))

print(rename_file("sample.txt", "new_sample.txt"))

print(delete_file("new_sample.txt"))