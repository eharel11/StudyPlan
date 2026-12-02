# Journal technique — Entrée 01

**Projet :** StudyPlan  
**Période :** Début du développement  
**Sujet :** Mise en place de l'environnement et première fonctionnalité

## Travail réalisé

Pour commencer le développement de StudyPlan, j'ai créé un dépôt GitHub et rédigé une première version du README présentant la vision du projet. J'ai également créé plusieurs issues correspondant aux principales fonctionnalités prévues, notamment la gestion des comptes, des cours, des évaluations et la planification automatique des périodes d'étude.

J'ai ensuite configuré mon environnement de développement avec Visual Studio Code, Git et Python. J'ai créé un environnement virtuel pour isoler les dépendances du projet et installé Django, le framework choisi pour développer l'application web.

Après avoir initialisé le projet Django, j'ai créé une première application appelée `core`. J'ai développé une page d'accueil simple qui affiche un message de bienvenue pour StudyPlan.

J'ai également ajouté trois tests automatisés pour vérifier que la page d'accueil est accessible et qu'elle contient les textes attendus. Enfin, j'ai configuré un workflow GitHub Actions afin que ces tests puissent être exécutés automatiquement lors des prochaines modifications envoyées sur GitHub.

## Difficultés rencontrées

J'ai rencontré quelques difficultés pendant la configuration de mon environnement. J'ai notamment dû installer une autre version de Python pour assurer sa compatibilité avec Django.

J'ai aussi rencontré une erreur d'importation lors de la configuration des URL. Django cherchait à importer `views` depuis le mauvais dossier. J'ai corrigé le problème en vérifiant les fichiers `urls.py` et en séparant correctement les URL du projet et celles de l'application `core`.

## Apprentissages

Cette première partie du projet m'a permis de mieux comprendre la structure d'une application Django, notamment le rôle des vues, des URL et des fichiers de configuration.

J'ai aussi appris à utiliser Git pour enregistrer les différentes étapes du développement et à créer des tests automatisés pour vérifier le fonctionnement d'une fonctionnalité.

## Prochaines étapes

La prochaine étape sera de commencer le développement des fonctionnalités principales de StudyPlan, notamment la gestion des comptes étudiants et l'enregistrement des cours et des évaluations.