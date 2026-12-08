# Journal technique — Entrée 02

## Décisions architecturales et conception des données

Pour ce deuxième jalon, je me suis principalement concentrée sur les choix d'architecture de StudyPlan et sur la conception de sa base de données.

Une des décisions importantes a été de conserver Django comme framework principal. Comme mon application devra gérer des comptes utilisateurs, des cours, des évaluations et des séances d'étude, je trouvais intéressant d'utiliser un framework qui offre déjà plusieurs outils pour développer ces fonctionnalités.

J'ai considéré d'autres possibilités, comme Flask et FastAPI. Flask est plus léger, mais il aurait fallu ajouter des bibliothèques pour certaines fonctionnalités. FastAPI aurait aussi été intéressant, surtout pour développer une API, mais je ne prévois pas séparer le frontend et le backend pour le moment. Django me semble donc mieux adapté à l'envergure actuelle de mon projet.

J'ai également décidé de conserver SQLite pour la première version. Cette base de données est simple à utiliser avec Django et ne nécessite pas de serveur supplémentaire. Si StudyPlan devait éventuellement accueillir beaucoup d'utilisateurs, je pourrais envisager une migration vers PostgreSQL.

## Obstacles et difficultés

Pendant ce deuxième jalon, le principal défi de conception a été de déterminer quelles informations devaient être enregistrées dans la base de données et comment les organiser.

## Ce que le schéma de données m'a appris

La création du schéma de données m'a permis de mieux comprendre les relations entre les différentes fonctionnalités de StudyPlan.

Par exemple, un étudiant peut avoir plusieurs cours, chaque cours peut contenir plusieurs évaluations et chaque évaluation peut nécessiter plusieurs séances d'étude.

J'ai aussi réalisé qu'il était important de distinguer les disponibilités d'un étudiant des séances réellement planifiées. Une disponibilité indique simplement qu'un étudiant peut étudier à un certain moment, tandis qu'une séance d'étude correspond à une période réservée pour préparer une évaluation précise.

Cette distinction sera importante lorsque je développerai la fonctionnalité de planification automatique.

## Prochaines étapes

Pour les prochains jalons, je souhaite commencer à créer les modèles Django correspondant au schéma de données, puis développer progressivement les fonctionnalités permettant d'ajouter des cours, des évaluations et des disponibilités.

La planification automatique sera développée par la suite, lorsque les données nécessaires pourront être enregistrées et consultées dans l'application.