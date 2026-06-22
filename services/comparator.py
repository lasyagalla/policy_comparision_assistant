from difflib import Differ


def compare_documents(
        legacy_text,
        modern_text
):

    differ = Differ()

    result = list(
        differ.compare(
            legacy_text.splitlines(),
            modern_text.splitlines()
        )
    )

    return "\n".join(result)