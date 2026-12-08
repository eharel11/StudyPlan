# ADR-001 — Choix du framework Django

## Contexte

StudyPlan est une application web destinée aux étudiants du cégep et de l'université. Elle doit leur permettre d'organiser leurs cours, leurs travaux, leurs examens et leurs périodes d'étude.

L'application devra éventuellement gérer des comptes utilisateurs, enregistrer des données dans une base de données et générer automatiquement des séances d'étude selon les disponibilités et les échéances.

Pour développer ces fonctionnalités, il est nécessaire de choisir un framework web qui facilite le développement et qui permet de structurer le projet de façon claire.

## Décision

J'ai choisi d'utiliser **Django**, un framework web basé sur Python.

Django offre plusieurs fonctionnalités intégrées qui seront utiles pour StudyPlan, notamment un système d'authentification, un ORM pour communiquer avec la base de données et des outils de tests automatisés.

Ce choix permet de commencer avec une structure organisée sans devoir développer toutes ces fonctionnalités à partir de zéro.

## Alternatives considérées

**Flask :** Ce framework Python est plus léger et flexible. Il aurait pu convenir au projet, mais plusieurs fonctionnalités, comme la gestion des utilisateurs et certaines interactions avec la base de données, auraient nécessité des bibliothèques supplémentaires.

**FastAPI :** Ce framework Python est particulièrement adapté à la création d'API. Il aurait été intéressant pour développer un backend séparé, mais StudyPlan n'a pas besoin d'une architecture aussi séparée pour sa première version.

## Conséquences

Le principal avantage de Django est qu'il permet de développer rapidement les fonctionnalités essentielles tout en conservant une bonne organisation du code.

Il fournit également des outils de sécurité, de gestion des données et de tests qui pourront être utilisés pendant les prochains jalons.

En revanche, Django impose certaines conventions et possède plusieurs composants qui ne seront pas nécessairement utilisés au début du projet. Il faudra aussi apprendre à bien comprendre son fonctionnement.

Malgré ces limites, Django représente un choix adapté à la portée actuelle de StudyPlan.