from pathlib import Path

def save_file(path: str, content: bytes):
    file_path = Path(path)
    file_path.write_bytes(content)
    return str(file_path)
