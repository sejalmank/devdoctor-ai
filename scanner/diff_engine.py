import difflib


def generate_diff(original_code, fixed_code):
    """
    Generate HTML diff between original and fixed code.
    """

    original = original_code.splitlines()
    fixed = fixed_code.splitlines()

    html = difflib.HtmlDiff(
        wrapcolumn=80
    ).make_table(
        original,
        fixed,
        fromdesc="Original",
        todesc="Fixed",
        context=True,
        numlines=3
    )

    return html