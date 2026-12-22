"""Isolated code-quality fixture for the Dev dismissal workflow."""


def add_sample_line(line: str, lines: list[str] = []) -> list[str]:
    """Return a sample list with the supplied line appended."""
    lines.append(line)
    return lines
