# ADR-002 — Choix de la base de données SQLite

## Contexte

StudyPlan doit conserver plusieurs types d'informations, notamment les comptes étudiants, les cours, les travaux, les examens et les périodes d'étude.

Ces données devront être reliées entre elles. Par exemple, un étudiant pourra avoir plusieurs cours et chaque cours pourra contenir plusieurs évaluations.

Il est donc nécessaire d'utiliser une base de données qui permet de stocker ces informations de manière structurée.

Comme StudyPlan est encore au début de son développement, je souhaite utiliser une solution simple à configurer et compatible avec Django.

## Décision

J'ai choisi d'utiliser **SQLite** comme base de données pour la première version de StudyPlan.

SQLite est directement pris en charge par Django et ne nécessite pas l'installation d'un serveur de base de données supplémentaire.

Les données sont enregistrées dans un fichier local, ce qui facilite le développement et les tests.

Ce choix me permet de me concentrer sur la création des fonctionnalités et sur la conception du modèle de données.

## Alternatives considérées

**PostgreSQL :** Cette base de données serait intéressante pour une application déployée avec plusieurs utilisateurs simultanés. Elle offre davantage de possibilités pour gérer les accès concurrents, mais nécessite une configuration supplémentaire.

**MySQL :** Il s'agit également d'une base de données relationnelle compatible avec Django. Elle pourrait répondre aux besoins de StudyPlan, mais demanderait aussi la configuration et la gestion d'un serveur.

## Conséquences

Le principal avantage de SQLite est sa simplicité. Il est possible de commencer rapidement le développement sans avoir à gérer un serveur de base de données.

SQLite est également suffisant pour tester les premières fonctionnalités de StudyPlan et construire le modèle de données.

Cependant, cette solution pourrait devenir moins adaptée si l'application accueille un grand nombre d'utilisateurs effectuant plusieurs opérations d'écriture simultanément.

Une migration vers PostgreSQL pourra donc être envisagée lors du déploiement de l'application, selon les besoins réels du projet.

Pour le moment, SQLite constitue un choix approprié pour la portée du jalon 2.