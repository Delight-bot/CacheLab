from flask import Flask, render_template, request
from algorithms import POLICIES, simulate

app = Flask(__name__)
EXAMPLE = "1 2 3 4 1 2 5 1 2 3 4 5"


def parse_pages(raw):
    tokens = raw.replace(",", " ").split()
    if len(raw) > 500 or not 1 <= len(tokens) <= 100:
        raise ValueError("Enter 1 to 100 page numbers in up to 500 characters.")
    if any(not t.isascii() or not t.isdigit() or len(t) > 3 for t in tokens):
        raise ValueError("Use whole numbers from 0 to 999, separated by spaces or commas.")
    return [int(t) for t in tokens]


@app.get("/")
def index():
    raw = request.args.get("pages", EXAMPLE)
    size = request.args.get("size", "3")
    results = {}
    error = None
    try:
        if size not in "1 2 3 4 5 6 7 8".split():
            raise ValueError("Choose a capacity from 1 to 8.")
        pages = parse_pages(raw)
        results = {p: simulate(pages, int(size), p) for p in POLICIES}
    except ValueError as exc:
        error = str(exc)
    return render_template("index.html", raw=raw, size=size, results=results,
                           policies=POLICIES, error=error)


if __name__ == "__main__":
    app.run()
