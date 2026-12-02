
from django.http import HttpResponse


def accueil(request):
    return HttpResponse(
        "<h1>Bienvenue sur StudyPlan!</h1>"
        "<p>Votre planificateur intelligent pour les études.</p>"
    )
