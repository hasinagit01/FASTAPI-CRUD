from database import setup_database
from services.task_service import TaskService

TASKS = [
    ("Configurer l'environnement de développement", "Installer Python, VSCode et les dépendances"),
    ("Créer la structure du projet", "Mettre en place les dossiers models, services, repositories"),
    ("Implémenter le modèle Task", "Créer le dataclass Task avec les champs nécessaires"),
    ("Créer le repository de base", "Implémenter BaseRepository avec les méthodes CRUD"),
    ("Implémenter TaskRepository", "Hériter de BaseRepository et ajouter les méthodes spécifiques"),
    ("Écrire les tests unitaires du repository", "Couvrir les cas nominaux et les cas d'erreur"),
    ("Implémenter TaskService", "Ajouter la logique métier autour du repository"),
    ("Écrire les tests unitaires du service", "Tester create, list, get, update, delete"),
    ("Créer le validateur de tâches", "Valider le titre, la description et l'ID"),
    ("Mettre en place la migration SQL", "Créer le fichier 001_initial_schema.sql"),
    ("Implémenter le mapper de modèles", "Convertir les lignes SQLite en objets Task"),
    ("Créer l'interface console", "Implémenter le menu interactif en ligne de commande"),
    ("Ajouter la gestion des erreurs métier", "Créer BusinessError et DuplicateError"),
    ("Convertir l'app en API REST", "Remplacer l'UI console par des endpoints HTTP"),
    ("Implémenter le Router", "Créer le registre de routes avec regex"),
    ("Créer ApiHandler", "Handler HTTP générique basé sur BaseHTTPRequestHandler"),
    ("Implémenter TaskController", "Routes /tasks et /tasks/{id}"),
    ("Ajouter les serializers", "Créer BaseSerializer et TaskSerializer avec enveloppe data"),
    ("Configurer les variables d'environnement", "Ajouter HOST, PORT, LOG_LEVEL, CORS_ORIGIN"),
    ("Mettre en place le logging", "Remplacer les print par le module logging"),
    ("Ajouter les headers CORS", "Gérer les requêtes preflight OPTIONS"),
    ("Implémenter la pagination", "Ajouter page, limit et meta dans GET /tasks"),
    ("Enrichir le meta de pagination", "Ajouter last_page, from, to, has_next_page"),
    ("Implémenter le delete multiple", "Remplacer delete par un bulk delete avec WHERE IN"),
    ("Créer le spec OpenAPI", "Documenter tous les endpoints en OpenAPI 3.0"),
    ("Intégrer Swagger UI", "Servir la doc interactive sur /docs"),
    ("Rédiger le userguide", "Documenter la structure, les endpoints et les commandes"),
    ("Optimiser les requêtes SQLite", "Ajouter des index sur les colonnes fréquemment filtrées"),
    ("Écrire les tests d'intégration API", "Tester les endpoints HTTP de bout en bout"),
    ("Préparer le déploiement", "Configurer les variables d'environnement de production"),
]

if __name__ == "__main__":
    setup_database()
    service = TaskService()
    inserted = 0

    for title, description in TASKS:
        try:
            service.create_task(title, description)
            inserted += 1
            print(f"  [{inserted:02d}] {title}")
        except Exception as e:
            print(f"  [SKIP] {title} — {e}")

    print(f"\n{inserted}/{len(TASKS)} tâches insérées.")
