
from django.test import TestCase
from django.urls import reverse


class AccueilTests(TestCase):

    def test_page_accueil_accessible(self):
        reponse = self.client.get(reverse("accueil"))
        self.assertEqual(reponse.status_code, 200)

    def test_titre_accueil(self):
        reponse = self.client.get(reverse("accueil"))
        self.assertContains(reponse, "Bienvenue sur StudyPlan!")

    def test_description_accueil(self):
        reponse = self.client.get(reverse("accueil"))
        self.assertContains(
            reponse,
            "Votre planificateur intelligent pour les études."
        )
