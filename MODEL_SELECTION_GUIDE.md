# MODEL_SELECTION_GUIDE

**Maxime Mangold Architect — NEWSITE**  
Révision : 30 décembre 2026 — remplace les recommandations antérieures de sélection des modèles.

## 01 — Objectif

Maintenir la qualité de la réflexion architecturale et du développement tout en optimisant le quota ChatGPT Plus partagé avec Codex. Choisir le niveau minimal suffisant, sans sacrifier la rigueur. Ce guide est une stratégie expérimentale, non une grille officielle de coûts ou de performances.

## 02 — Configurations observées dans l'interface

Modèles prioritaires : GPT-6.2 Sol et GPT-6.3 Astra. Les deux proposent quatre niveaux : Élevé, Très élevé, Max, Ultra. Instantané est à privilégier pour les échanges simples lorsqu'il est disponible et compatible avec la tâche.

Les autres modèles visibles (GPT-6.2 Astra, GPT-6.1 Terra, GPT-6.1 Sol, GPT-6 Astra, GPT-6 Sol, GPT-6 Luna, GPT-5.6 Luna) ne sont pas prioritaires dans notre méthode initiale. Leur exclusion n'est pas un jugement de performance mesuré.

| Niveau | Usage recommandé |
|---|---|
| Élevé | Réglage par défaut : tâches cadrées, exécution, corrections |
| Très élevé | Analyse complexe, conception, interactions techniques |
| Max | Arbitrage difficile, architecture technique, blocage persistant |
| Ultra | Exception motivée après échec des niveaux inférieurs ou enjeu majeur |

Si un réglage de vitesse indépendant est proposé, conserver Standard par défaut. Ne pas confondre vitesse et effort de raisonnement. Ne pas inventer de multiplicateurs de consommation.

## 03 — Sélection par tâche

| Tâche | Modèle conseillé | Niveau |
|---|---|---|
| Questions simples, reformulation, clarification | Instantané | — |
| Discussion et critique d'une maquette | GPT-6.2 Sol | Élevé |
| Critique approfondie de direction artistique | GPT-6.2 Sol | Très élevé |
| Analyse d'une référence | GPT-6.2 Sol | Élevé |
| Comparaison de plusieurs références | GPT-6.2 Sol | Très élevé |
| Analyse de nombreuses archives MARCH / Drive | GPT-6.3 Astra | Très élevé |
| Synthèse conceptuelle PRAE / MARCH / Atelier Amont | GPT-6.2 Sol | Très élevé, Max si nécessaire |
| Définition d'une nouvelle version | GPT-6.3 Astra | Très élevé |
| Maquette fonctionnelle, exécution d'un brief validé | GPT-6.3 Astra | Élevé |
| Interaction complexe, transition Grid / projet | GPT-6.3 Astra | Très élevé |
| Marges, typographie, intégration des médias | GPT-6.3 Astra | Élevé |
| GitHub, sauvegardes, tests et corrections courantes | GPT-6.3 Astra | Élevé |
| Bug persistant ou refonte technique complexe | GPT-6.3 Astra | Max si justifié |
| Blocage exceptionnel non résolu | GPT-6.3 Astra | Ultra si justifié |

Cette répartition Sol / Astra est une hypothèse opérationnelle, non une limitation de leurs capacités. Ne pas changer de modèle inutilement au milieu d'une tâche cohérente.

## 04 — Protocole de collaboration

Avant chaque changement significatif de phase, indiquer brièvement :

> Prochaine étape : [objectif précis]  
> Modèle recommandé : [nom exact] — [niveau exact]  
> Justification : [une phrase]  
> Validation nécessaire : [oui/non]

Si la configuration actuelle suffit, poursuivre sans demander une validation supplémentaire pour chaque petite opération. Si un changement est nécessaire avant une tâche coûteuse, attendre que Maxime effectue la sélection. Ne pas prétendre avoir changé le modèle ou connaître le quota restant sans accès confirmé à ces informations.

Séparer réflexion, décision et exécution. Ne pas transformer une discussion en lancement automatique d'une nouvelle version. Réutiliser les synthèses existantes, éviter les relectures intégrales redondantes, limiter les variantes aux hypothèses réellement utiles et conserver les versions validées. Préférer des étapes testables, des modifications ciblées et des points de sauvegarde cohérents.

## 05 — Application immédiate : reprise V3

| Phase | Configuration de départ |
|---|---|
| Vérifier l'état réel du travail interrompu, lire le message de reprise et recadrer | GPT-6.3 Astra — Élevé |
| Arbitrer une question conceptuelle encore ouverte, si nécessaire | GPT-6.2 Sol — Très élevé |
| Développer la Grid commune et sa relation à PRAE après validation | GPT-6.3 Astra — Très élevé |
| Développer les expériences intérieures sur le projet pilote AEC | GPT-6.3 Astra — Élevé ; Très élevé si interaction complexe |
| Critiquer et comparer les essais | GPT-6.2 Sol — Très élevé |
| Exécuter les ajustements validés | GPT-6.3 Astra — Élevé |

Le message de reprise de Maxime prime sur ce tableau pour le périmètre et l'ordre exact des travaux. Ne pas lancer trois sites complets ni écraser la V2. Vérifier les fichiers, les changements non enregistrés et les commits avant de reprendre une exécution interrompue. Préserver les apports de MARCH et Atelier Amont sans présumer qu'ils imposent de nouvelles variantes d'accueil.

## 06 — Mesure et révision

Pendant environ dix jours de travail réel, observer les quotas sur cinq heures et hebdomadaires, les interruptions, la qualité des résultats, les reprises nécessaires et le temps gagné. Comparer autant que possible des tâches similaires. Le nombre de messages seul ne mesure pas la consommation.

Ne pas prédire une date de restriction ni annoncer un gain chiffré sans données suffisantes. ChatGPT et Codex partagent une allowance dont la consommation varie selon le modèle et la tâche. Les conditions commerciales et les interfaces peuvent évoluer.

Réviser ce guide sur la base des observations, avant de recommander un achat de crédits ou un changement d'abonnement.

## 07 — Articulation avec AGENTS.md

AGENTS.md doit référencer ce guide comme règle de sélection des modèles pour NEWSITE. Conserver les autres instructions existantes. En cas de divergence, signaler le conflit à Maxime plutôt que modifier silencieusement les règles de travail.
