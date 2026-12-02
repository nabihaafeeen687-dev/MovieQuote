from collections import Counter, defaultdict

from modules.text import detokenize, tokenize

END_TOKEN = "<end>"


def build_model(dialogues, order):
    """Count next-token frequencies for a unigram, bigram, or trigram."""
    if order not in (1, 2, 3):
        raise ValueError("Model order must be 1, 2, or 3.")

    counts = defaultdict(Counter)
    for dialogue in dialogues:
        words = tokenize(dialogue)
        if not words:
            continue
        words.append(END_TOKEN)
        for index, word in enumerate(words):
            context_length = min(order - 1, index)
            context = tuple(words[index - context_length:index])
            counts[context][word] += 1

    return {"order": order, "counts": counts}


def _candidates(model, prompt):
    context = tokenize(prompt)
    counts = model["counts"]
    for size in range(min(model["order"] - 1, len(context)), -1, -1):
        key = tuple(context[-size:]) if size else ()
        if counts.get(key):
            return key, counts[key]
    return (), Counter()


def next_word_predictions(model, prompt, limit=3):
    context, candidates = _candidates(model, prompt)
    total = sum(candidates.values())
    if not total:
        return {"context": context, "predictions": []}

    predictions = [
        {
            "word": "(end of line)" if word == END_TOKEN else word,
            "count": count,
            "probability": count / total,
        }
        for word, count in sorted(
            candidates.items(), key=lambda item: (-item[1], item[0])
        )[:limit]
    ]
    return {"context": context, "predictions": predictions}


def compare_models(models, prompt):
    labels = {1: "Unigram", 2: "Bigram", 3: "Trigram"}
    comparison = []
    for order, model in models.items():
        result = next_word_predictions(model, prompt)
        comparison.append(
            {
                "label": labels[order],
                "context": (
                    "all words"
                    if order == 1
                    else " ".join(result["context"]) or "start of line"
                ),
                "predictions": result["predictions"],
            }
        )
    return comparison


def continue_dialogue(model, prompt, limit=20):
    """Greedily continue a prompt using the highest-count trigram."""
    context = tokenize(prompt)
    generated = []
    for _ in range(limit):
        _, candidates = _candidates(model, detokenize(context))
        if not candidates:
            break
        word = max(candidates.items(), key=lambda item: (item[1], item[0]))[0]
        if word == END_TOKEN:
            break
        generated.append(word)
        context.append(word)
    return detokenize(generated)
