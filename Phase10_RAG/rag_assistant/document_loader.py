from pathlib import Path

def load_txt(file_path: str) -> list[dict]:
    with open(Path(file_path), "r") as file:
        return [{
            "text": file.read(),
            "metadata": {
                "source": Path(file_path).name
            }
        }]


# print(load_txt("sample.txt"))