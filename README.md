# Heart Disease Risk Prediction

A website that estimates a person's risk of heart disease from a few health details and explains the result with AI.

Third Year Agile Processes Group Project (SD3A, Group 1): Milo Crowley, Isaac Ring, Mark O'Mahony, Calum Smith.

**Live site:** https://heart-disease-risk-predictor-olxg.onrender.com
(It can take about a minute to load if nobody has used it recently.)

This is a student project and not a medical diagnosis.

## How it works

1. You fill in a form with your health details.
2. A machine learning model gives your risk as a percentage (Low, Medium or High).
3. The site shows similar patients from the dataset.
4. AI explains the result in a few bullet points.

## Run it on your computer

```
git clone https://github.com/ZacRing/Heart_disease_risk_prediction_model.git
cd Heart_disease_risk_prediction_model
py -V:3.12 -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Create a file called `.env` in the main folder with:

```
GEMINI_API_KEY=your_gemini_key
CREWAI_TRACING_ENABLED=false
CREWAI_DISABLE_TELEMETRY=true
DJANGO_SECRET_KEY=any_long_random_text
DJANGO_DEBUG=True
DJANGO_ALLOWED_HOSTS=127.0.0.1,localhost
```

Get a free Gemini key at https://aistudio.google.com. Never upload `.env` to GitHub.

Then start the site:

```
cd django_website
..\.venv\Scripts\python.exe manage.py migrate
..\.venv\Scripts\python.exe manage.py runserver
```

Open http://127.0.0.1:8000/

## Tests

```
cd django_website
..\.venv\Scripts\python.exe manage.py test
```

## CI/CD

- **CI:** every push or pull request to `main` runs the tests automatically on GitHub Actions.
- **CD:** if the tests pass, Render automatically updates the live site.