from django.test import TestCase


# tests for the heart disease website
# github runs these automatically every time someone pushes code
class WebsiteTests(TestCase):

    # a normal patient that should pass the form checks
    valid_patient = {
        "age_years": 50,
        "is_male": "1",
        "height": 175,
        "weight": 80,
        "ap_hi": 130,
        "ap_lo": 85,
        "cholesterol": "1",
        "gluc": "1",
        "smoke": "0",
        "alco": "0",
        "active": "1",
    }

    # the form page should open without errors
    def test_form_page_loads(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "predictions/index.html")

    # filling in the form should run the model and show the results page
    def test_prediction_shows_results_page(self):
        response = self.client.post("/", self.valid_patient)
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "predictions/results.html")

    # the results should include a percentage
    def test_results_show_a_percentage(self):
        response = self.client.post("/", self.valid_patient)
        self.assertContains(response, "%")

    # a silly age should be rejected and send them back to the form
    def test_bad_age_goes_back_to_form(self):
        bad_patient = dict(self.valid_patient)
        bad_patient["age_years"] = 500
        response = self.client.post("/", bad_patient)
        self.assertTemplateUsed(response, "predictions/index.html")

    # opening the ai page without filling in the form should not crash
    # this also means the test never calls gemini so it doesnt use up our free limit
    def test_ai_page_without_form_returns_nothing(self):
        response = self.client.get("/ai-explanation/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"explanation": None})