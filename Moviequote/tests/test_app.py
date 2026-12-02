import unittest

from app import app
from modules.ngram import build_model, next_word_predictions
from modules.text import tokenize


class MovieQuoteTests(unittest.TestCase):
    def test_preprocessing_tokenizes_case_and_punctuation(self):
        self.assertEqual(tokenize("Hello, Night!"), ["hello", ",", "night", "!"])

    def test_models_calculate_contextual_probabilities(self):
        lines = ["the blue door opens", "the blue door closes"]
        model = build_model(lines, order=3)
        result = next_word_predictions(model, "the blue door")
        self.assertEqual(result["predictions"][0]["word"], "closes")
        self.assertAlmostEqual(result["predictions"][0]["probability"], 0.5)

    def test_flask_form_renders_all_model_comparisons(self):
        response = app.test_client().post(
            "/", data={"prompt": "The moon is only a streetlight"}
        )
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Unigram", response.data)
        self.assertIn(b"Bigram", response.data)
        self.assertIn(b"Trigram", response.data)
        self.assertIn(b"Most frequent words", response.data)


if __name__ == "__main__":
    unittest.main()
