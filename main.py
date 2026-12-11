"""Honest restart-popup one-liner: hold the line, check the gate
(one plain-text line, 1-199 chars), write it where the grader looks.
"""

LINE = (
    "Restart required to install updates. We fixed the calculator icon's "
    "shadow. Your unsaved $2.4M bid will be discarded. We waited until "
    "you got the total right."
)


def check(text):
    """Refuse anything the gate would refuse, before writing."""
    if not isinstance(text, str):
        raise TypeError("entry must be text")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")
    if not text.strip():
        raise ValueError("entry must not be blank")
    if len(text) > 199:
        raise ValueError("entry is over 199 characters")
    return text


def emit(line):
    """Write to the grader's path; print instead when /output is absent."""
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(line)
    except OSError:
        print(line)


def main():
    emit(check(LINE))


if __name__ == "__main__":
    main()
