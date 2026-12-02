# MovieQuote

A beginner-friendly Flask mini-project that predicts dialogue continuations
using locally implemented unigram, bigram, and trigram models. The included CSV
contains original movie-style sample lines. It does not use external AI APIs.

## Project files

```text
Moviequote/
├── app.py
├── dataset/
│   └── dialogues.csv
├── modules/
│   ├── __init__.py
│   ├── dataset.py
│   ├── ngram.py
│   └── text.py
├── static/
│   ├── script.js
│   └── style.css
├── templates/
│   └── index.html
├── tests/
│   ├── __init__.py
│   └── test_app.py
├── requirements.txt
└── render.yaml
```

## Run locally in VS Code (Windows)

1. Open this folder in VS Code, then select **Terminal → New Terminal**.
2. Create and activate a virtual environment:

   ```powershell
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

   If PowerShell blocks activation, run `.venv\Scripts\activate.bat` in
   Command Prompt instead.
3. Install packages:

   ```powershell
   python -m pip install -r requirements.txt
   ```
4. Run the tests:

   ```powershell
   python -m unittest discover -v
   ```
5. Start the website:

   ```powershell
   python app.py
   ```
6. Open `http://127.0.0.1:5000`. Stop the local server with **Ctrl+C**.

The app listens on `0.0.0.0` so a host can receive requests. That address is
for binding/listening; it is not a permanent public URL. A local server must
be running for the local link to work.

## Edit the CSV

Edit `dataset/dialogues.csv`. Keep the `dialogue` header and add one sentence
per row. Quote CSV values containing commas or quotation marks; spreadsheet
apps can write the quoting automatically.

## Publish a persistent link with Render

The included `render.yaml` is a deployment blueprint. To publish:

1. Create a GitHub repository and upload/push this project folder to it.
2. Sign in to Render and connect the GitHub account that contains the repo.
3. In Render, choose **New → Blueprint**, select the repository, and approve
   the `moviequote` web service described by `render.yaml`.
4. Wait for the first deployment to finish. Render will show a public
   `https://...onrender.com` address; open that address to use the site.
5. Future pushes to the connected branch can redeploy the site automatically.

The public URL is created by the hosting provider during deployment; it cannot
be known in advance. Free hosting may sleep when idle and take a short time to
wake on the next visit.
