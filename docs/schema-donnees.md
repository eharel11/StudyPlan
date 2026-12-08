# Schéma de données — StudyPlan

## 1. Présentation

StudyPlan est une application web permettant aux étudiants de gérer leurs cours, leurs évaluations et leurs périodes d'étude.

La base de données sera relationnelle et utilisera SQLite pour la première version. Django permettra de manipuler les données à l'aide de son ORM.

Le modèle comprend cinq tables principales.

## 2. Description des tables

### Table Utilisateur

Cette table représente les étudiants inscrits sur StudyPlan. Elle sera gérée par le système d'authentification intégré à Django.

| Champ | Type | Description |
|---|---|---|
| id | Entier, PK | Identifiant unique |
| username | Texte | Nom d'utilisateur |
| email | Texte | Adresse courriel |
| password | Texte | Mot de passe stocké sous forme de hachage |

**Relation :** Un utilisateur peut posséder plusieurs cours et plusieurs disponibilités.

### Table Cours

Cette table contient les cours ajoutés par un étudiant.

| Champ | Type | Description |
|---|---|---|
| id | Entier, PK | Identifiant unique |
| utilisateur_id | Entier, FK | Référence à l'utilisateur |
| nom | Texte | Nom du cours |
| code | Texte | Code du cours |
| session | Texte | Session universitaire ou collégiale |

**Relation :** Un cours appartient à un utilisateur et peut contenir plusieurs évaluations.

### Table Évaluation

Cette table contient les travaux et examens à préparer.

| Champ | Type | Description |
|---|---|---|
| id | Entier, PK | Identifiant unique |
| cours_id | Entier, FK | Référence au cours |
| titre | Texte | Nom du travail ou de l'examen |
| type | Texte | Travail ou examen |
| date_echeance | Date et heure | Date limite |
| priorite | Entier | Niveau de priorité |
| duree_estimee | Entier | Temps de préparation estimé en minutes |

**Relation :** Une évaluation appartient à un cours et peut être associée à plusieurs séances d'étude.

### Table Disponibilité

Cette table représente les périodes pendant lesquelles un étudiant est disponible pour étudier.

| Champ | Type | Description |
|---|---|---|
| id | Entier, PK | Identifiant unique |
| utilisateur_id | Entier, FK | Référence à l'utilisateur |
| jour_semaine | Entier | Jour de la semaine, de 0 à 6 |
| heure_debut | Heure | Début de la disponibilité |
| heure_fin | Heure | Fin de la disponibilité |

**Relation :** Une disponibilité appartient à un utilisateur. Elle représente une plage horaire hebdomadaire récurrente.

### Table Séance d'étude

Cette table contient les séances d'étude prévues dans le calendrier.

| Champ | Type | Description |
|---|---|---|
| id | Entier, PK | Identifiant unique |
| evaluation_id | Entier, FK | Référence à l'évaluation |
| date_debut | Date et heure | Début de la séance |
| date_fin | Date et heure | Fin de la séance |
| statut | Texte | Planifiée ou terminée |

**Relation :** Une séance d'étude est associée à une évaluation.

## 3. Relations entre les tables

- Utilisateur (1) → (N) Cours
- Utilisateur (1) → (N) Disponibilité
- Cours (1) → (N) Évaluation
- Évaluation (1) → (N) Séance d'étude

Les clés étrangères permettront de maintenir les relations entre les différentes tables.

## 4. Règles de gestion

Les règles suivantes devront être respectées lors du développement :

- Chaque cours appartient à un seul utilisateur.
- Chaque évaluation appartient à un seul cours.
- Une disponibilité doit avoir une heure de fin supérieure à son heure de début.
- Une séance d'étude doit avoir une date de fin supérieure à sa date de début.
- Les séances d'étude doivent être planifiées avant l'échéance de leur évaluation.
- Un utilisateur doit uniquement pouvoir consulter et modifier ses propres données.

## 5. Choix de conception

Le modèle utilise des relations un-à-plusieurs pour représenter les cours, les évaluations et les séances d'étude.

Les disponibilités sont enregistrées séparément des séances planifiées. Cela permet à StudyPlan de distinguer les moments où un étudiant peut étudier des périodes réellement réservées dans son calendrier.

La table Séance d'étude est reliée directement à Évaluation pour faciliter le suivi du temps consacré à chaque travail ou examen.
