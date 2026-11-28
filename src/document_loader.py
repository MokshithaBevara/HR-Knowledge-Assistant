from pathlib import Path


def load_document(file_path="data/Hrhandbook.txt"):

    path = Path(file_path)

    # Check whether the document exists
    if not path.exists():
        raise FileNotFoundError(
            f"HR handbook not found: {file_path}"
        )

    try:
        # Read document content
        with open(path, "r", encoding="utf-8") as file:
            text = file.read()

        # Check whether the document is empty
        if not text.strip():
            raise ValueError("The HR handbook is empty.")

        return text

    except UnicodeDecodeError as error:
        raise ValueError(
            "Unable to decode the HR handbook. "
            "Please check its text encoding."
        ) from error

    except OSError as error:
        raise RuntimeError(
            "Unable to read the HR handbook."
        ) from error