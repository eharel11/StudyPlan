# ADR-003 — Organisation du code en applications Django

## Contexte

StudyPlan devra éventuellement offrir plusieurs fonctionnalités, notamment la gestion des comptes étudiants, des cours, des travaux, des examens et des séances d'étude.

Pour le moment, le projet contient une application Django appelée `core`, qui sert à afficher la page d'accueil.

À mesure que de nouvelles fonctionnalités seront ajoutées, il sera important de conserver une structure claire pour faciliter le développement, les tests et la maintenance du code.

## Décision

J'ai décidé d'organiser StudyPlan en plusieurs applications Django, chacune ayant une responsabilité précise.

L'application `core` servira aux pages générales du site. Une application `accounts` pourra être créée pour gérer les comptes étudiants et une application `planner` regroupera la gestion des cours, des évaluations et des séances d'étude.

Cette organisation permettra de séparer les différentes parties du projet tout en conservant une configuration Django commune.

Les applications `accounts` et `planner` seront créées lorsque leurs fonctionnalités commenceront à être développées.

## Alternatives considérées

**Une seule application Django :** Il serait possible de regrouper toutes les fonctionnalités dans `core`. Cette solution serait plus simple au départ, mais pourrait rendre le code plus difficile à organiser lorsque StudyPlan deviendra plus complexe.

**Une architecture avec un backend et un frontend séparés :** Une autre possibilité serait de développer une API avec Django ou FastAPI et une interface distincte avec React. Cette approche offrirait davantage de flexibilité, mais augmenterait la complexité du développement et du déploiement.

## Conséquences

Le principal avantage de cette décision est de faciliter l'organisation du projet. Chaque application aura un rôle défini, ce qui permettra de retrouver plus facilement le code associé à une fonctionnalité.

Cette séparation pourra également faciliter l'ajout de tests et les modifications futures.

En revanche, il faudra faire attention aux dépendances entre les applications. Par exemple, les cours et les évaluations devront être associés aux comptes étudiants.

Cette organisation demande donc un peu plus de planification, mais elle devrait faciliter l'évolution de StudyPlan pendant les prochains jalons.