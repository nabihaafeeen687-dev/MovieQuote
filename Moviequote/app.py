import os
from pathlib import Path

from flask import Flask, render_template, request

from modules.dataset import load_dialogues
from modules.ngram import build_model, compare_models, continue_dialogue
from modules.text import tokenize

BASE_DIR = Path(__file__).resolve().parent
app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 16 * 1024


@app.route("/", methods=["GET", "POST"])
def index():
    dialogues = load_dialogues(BASE_DIR / "dataset" / "dialogues.csv")
    prompt = ""
    result = None
    comparison = []
    error = None

    if request.method == "POST":
        prompt = request.form.get("prompt", "").strip()[:500]
        if not prompt:
            error = "Enter a line of dialogue first."
        else:
            models = {
                order: build_model(dialogues, order)
                for order in (1, 2, 3)
            }
            comparison = compare_models(models, prompt)
            result = continue_dialogue(models[3], prompt, limit=20)

    tokens = [token for line in dialogues for token in tokenize(line)]
    word_frequencies = {}
    for token in tokens:
        if token.isalpha():
            word_frequencies[token] = word_frequencies.get(token, 0) + 1
    most_common = sorted(
        word_frequencies.items(), key=lambda item: (-item[1], item[0])
    )[:10]

    return render_template(
        "index.html",
        prompt=prompt,
        result=result,
        comparison=comparison,
        error=error,
        dialogue_count=len(dialogues),
        token_count=len(tokens),
        vocabulary_size=len(set(tokens)),
        most_common=most_common,
        samples=dialogues[:3],
    )


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "5000"))
    app.run(host="0.0.0.0", port=port, debug=False)
