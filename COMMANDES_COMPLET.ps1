################################################################################
# Guide Complet DevSecOps - Commandes Pas à Pas
# Pour Windows PowerShell
################################################################################

Write-Host "
╔════════════════════════════════════════════════════════════════╗
║       DevSecOps - Guide Complet Pas a Pas                    ║
║       Pour débutants - Instructions détaillées                ║
╚════════════════════════════════════════════════════════════════╝
" -ForegroundColor Cyan

Write-Host "`n" 
Write-Host "//// ÉTAPE 1 : VÉRIFIER LES PRÉREQUIS ////" -ForegroundColor Yellow

Write-Host "`n1. Vérifier Docker:" -ForegroundColor Green
Write-Host "   $ docker --version" -ForegroundColor Gray
Write-Host "   Résultat attendu: Docker version 20.x.x ou supérieur`n" -ForegroundColor DarkGray

Write-Host "2. Vérifier Python (optionnel):" -ForegroundColor Green
Write-Host "   $ python --version" -ForegroundColor Gray
Write-Host "   Résultat attendu: Python 3.8 ou supérieur`n" -ForegroundColor DarkGray

Write-Host "3. Vérifier Git:" -ForegroundColor Green
Write-Host "   $ git --version" -ForegroundColor Gray
Write-Host "   Résultat attendu: git version 2.x.x`n" -ForegroundColor DarkGray

################################################################################

Write-Host "`n"
Write-Host "//// ÉTAPE 2 : PRÉPARER LE PROJET ////" -ForegroundColor Yellow

Write-Host "`n1. Se placer dans le répertoire du projet:" -ForegroundColor Green
Write-Host "   $ cd C:\Users\Messaoud\Documents\DevSecOps" -ForegroundColor Gray
Write-Host "   ou $ cd Desktop\DevSecOps" -ForegroundColor Gray

Write-Host "`n2. Vérifier la structure:" -ForegroundColor Green
Write-Host "   $ dir" -ForegroundColor Gray
Write-Host "   Résultat attendu:" -ForegroundColor DarkGray
Write-Host "   app/
#       .github/
#       docker-compose.yml
#       README.md
#       .gitignore
#       .trivyignore" -ForegroundColor DarkGray

################################################################################

Write-Host "`n`n"
Write-Host "//// ÉTAPE 3 : CONSTRUIRE L'IMAGE DOCKER ////" -ForegroundColor Yellow

Write-Host "`n1. Construire l'image:" -ForegroundColor Green
Write-Host "   $ docker build -t vulnerable-app:latest ./app" -ForegroundColor Gray

Write-Host "`n   Cela fera:" -ForegroundColor DarkGray
Write-Host "   ✓ Télécharger python:3.9-slim (si pas en local)
#   ✓ Copier app.py et requirements.txt
#   ✓ Installer Flask et requests
#   ✓ Préparer le conteneur" -ForegroundColor DarkGray

Write-Host "`n   Durée: 1-3 minutes selon votre connexion internet" -ForegroundColor Cyan

Write-Host "`n2. Vérifier que l'image est créée:" -ForegroundColor Green
Write-Host "   $ docker images | grep vulnerable-app" -ForegroundColor Gray
Write-Host "   Résultat attendu: Liste l'image avec la taille (~500MB)" -ForegroundColor DarkGray

################################################################################

Write-Host "`n`n"
Write-Host "//// ÉTAPE 4 : LANCER L'APPLICATION ////" -ForegroundColor Yellow

Write-Host "`n1. Nettoyer les anciens conteneurs (optionnel):" -ForegroundColor Green
Write-Host "   $ docker-compose down -v" -ForegroundColor Gray

Write-Host "`n2. Démarrer les services:" -ForegroundColor Green
Write-Host "   $ docker-compose up -d" -ForegroundColor Gray

Write-Host "`n   Résultat attendu:" -ForegroundColor DarkGray
Write-Host "   ✓ devsecops-vulnerable-app Started" -ForegroundColor DarkGray

Write-Host "`n3. Attendre 5-10 secondes que l'app démarre" -ForegroundColor Cyan

Write-Host "`n4. Vérifier les services en cours:" -ForegroundColor Green
Write-Host "   $ docker ps" -ForegroundColor Gray
Write-Host "   Résultat attendu:" -ForegroundColor DarkGray
Write-Host "   ✓ devsecops-vulnerable-app STATUS: Up X minutes" -ForegroundColor DarkGray
Write-Host "   ✓ PORTS: 0.0.0.0:5000->5000/tcp" -ForegroundColor DarkGray

Write-Host "`n5. Voir les logs de l'appli:" -ForegroundColor Green
Write-Host "   $ docker logs devsecops-vulnerable-app" -ForegroundColor Gray
Write-Host "   Résultat attendu: Voir les logs Flask avec 'WARNING: This is a development server'" -ForegroundColor DarkGray

################################################################################

Write-Host "`n`n"
Write-Host "//// ÉTAPE 5 : TESTER L'APPLICATION ////" -ForegroundColor Yellow

Write-Host "`n1. Page d'accueil:" -ForegroundColor Green
Write-Host "   $ curl http://localhost:5000" -ForegroundColor Gray
Write-Host "   Ou ouvrir: http://localhost:5000 dans le navigateur" -ForegroundColor DarkGray
Write-Host "   Résultat: Page HTML avec titre 'Application Vulnérable DevSecOps'" -ForegroundColor DarkGray

Write-Host "`n2. Health Check:" -ForegroundColor Green
Write-Host "   $ curl http://localhost:5000/health" -ForegroundColor Gray
Write-Host "   Résultat attendu: {'status': 'ok'}" -ForegroundColor DarkGray

################################################################################

Write-Host "`n`n"
Write-Host "//// ÉTAPE 6 : EXPLOITER L'INJECTION SQL ////" -ForegroundColor Yellow

Write-Host "`nCTTE VULNÉRABILITÉ EXISTE VOLONTAIREMENT POUR LA FORMATION!`n" -ForegroundColor Red

Write-Host "1. Recherche normale (sûre):" -ForegroundColor Green
Write-Host "   `$query = 'admin'" -ForegroundColor Gray
Write-Host "   `$ curl `"http://localhost:5000/search?query=admin`"" -ForegroundColor Gray
Write-Host "   Résultat: Affiche 1 utilisateur (admin)" -ForegroundColor DarkGray

Write-Host "`n2. Injection SQL simple:" -ForegroundColor Green
Write-Host "   `$ curl `"http://localhost:5000/search?query=admin' OR '1'='1`"" -ForegroundColor Gray
Write-Host "   Résultat attendu:" -ForegroundColor DarkGray
Write-Host "   ✓ Voir TOUS les utilisateurs (admin ET user)" -ForegroundColor DarkGray
Write-Host "   ✓ Voir leurs MOTS DE PASSE : password123 et user456" -ForegroundColor DarkGray
Write-Host "   Cette faille montre l'importance de valider les inputs!" -ForegroundColor Yellow

Write-Host "`n3. Injection SQL avancée (union-based):" -ForegroundColor Green
Write-Host "   `$ curl `"http://localhost:5000/search?query=%' UNION SELECT 1,2,3,4 -- `"" -ForegroundColor Gray
Write-Host "   Résultat: Voir les résultats de l'UNION query" -ForegroundColor DarkGray

Write-Host "`n4. Voir les passwords non hashés:" -ForegroundColor Green
Write-Host "   `$ curl `"http://localhost:5000/search?query=%`"" -ForegroundColor Gray
Write-Host "   Résultat: Tous les utilisateurs avec passwords en clair" -ForegroundColor DarkGray

################################################################################

Write-Host "`n`n"
Write-Host "//// ÉTAPE 7 : TESTER LE XSS (Cross-Site Scripting) ////" -ForegroundColor Yellow

Write-Host "`nCTTE VULNÉRABILITÉ EXISTE VOLONTAIREMENT POUR LA FORMATION!`n" -ForegroundColor Red

Write-Host "1. XSS simple (alert):" -ForegroundColor Green
Write-Host "   `$ curl `"http://localhost:5000/reflect?param=<script>alert('XSS')</script>`"" -ForegroundColor Gray
Write-Host "   Résultat: Le code <script> est dans le HTML" -ForegroundColor DarkGray
Write-Host "   Danger: Si un utilisateur clique ce lien, le JS s'exécute!" -ForegroundColor Yellow

Write-Host "`n2. XSS avec onerror:" -ForegroundColor Green
Write-Host "   `$ curl `"http://localhost:5000/reflect?param=<img src=x onerror=alert('XSS')>`"" -ForegroundColor Gray
Write-Host "   Résultat: Même injection possible" -ForegroundColor DarkGray

Write-Host "`n3. Volume par navigateur (meilleure visualisation):" -ForegroundColor Green
Write-Host "   Ouvrir ce lien dans le navigateur:" -ForegroundColor Cyan
Write-Host "   http://localhost:5000/reflect?param=<h1>HACKED</h1>" -ForegroundColor Cyan
Write-Host "   ou" -ForegroundColor Gray
Write-Host "   http://localhost:5000/reflect?param=<script>console.log('XSS Works!')</script>" -ForegroundColor Cyan

################################################################################

Write-Host "`n`n"
Write-Host "//// ÉTAPE 8 : SCANNER AVEC TRIVY (VULNÉRABILITÉS DOCKER) ////" -ForegroundColor Yellow

Write-Host "`n1. Installation de Trivy (s'il ne l'est pas):" -ForegroundColor Green
Write-Host "   Les commandes:" -ForegroundColor DarkGray
Write-Host "   - Windows (Chocolatey): choco install trivy" -ForegroundColor Gray
Write-Host "   - Ou dockerfile d'utiliser l'image Docker directement" -ForegroundColor Gray

Write-Host "`n2. Scanner l'image avec Trivy via Docker:" -ForegroundColor Green
Write-Host "   `$ docker run --rm -v /var/run/docker.sock:/var/run/docker.sock ^" -ForegroundColor Gray
Write-Host "      aquasecurity/trivy image vulnerable-app:latest" -ForegroundColor Gray

Write-Host "`n   Résultat attendu:" -ForegroundColor DarkGray
Write-Host "   ✓ CRITICAL vulnerabilities: 1-2 (e.g. CVE-2021-...)" -ForegroundColor DarkGray
Write-Host "   ✓ HIGH vulnerabilities: 3-5" -ForegroundColor DarkGray
Write-Host "   ✓ Package: Flask 2.3.0 CRITICAL" -ForegroundColor DarkGray
Write-Host "   ✓ Package: requests 2.28.0 HIGH" -ForegroundColor DarkGray

Write-Host "`n3. Scanner avec rapport JSON:" -ForegroundColor Green
Write-Host "   `$ docker run --rm -v /var/run/docker.sock:/var/run/docker.sock ^" -ForegroundColor Gray
Write-Host "      aquasecurity/trivy image --format json --output report.json ^" -ForegroundColor Gray
Write-Host "      vulnerable-app:latest" -ForegroundColor Gray
Write-Host "   `$ cat report.json" -ForegroundColor Gray

################################################################################

Write-Host "`n`n"
Write-Host "//// ÉTAPE 9 : SCANNER LES DÉPENDANCES PYTHON (SAFETY) ////" -ForegroundColor Yellow

Write-Host "`n1. Installer Safety:" -ForegroundColor Green
Write-Host "   `$ pip install safety" -ForegroundColor Gray

Write-Host "`n2. Scanner les dépendances:" -ForegroundColor Green
Write-Host "   `$ cd app" -ForegroundColor Gray
Write-Host "   `$ safety check" -ForegroundColor Gray

Write-Host "`n   Résultat attendu:" -ForegroundColor DarkGray
Write-Host "   ✓ Flask 2.3.0: 1 vulnerability (Werkzeug issue)" -ForegroundColor DarkGray
Write-Host "   ✓ requests 2.28.0: 1 vulnerability" -ForegroundColor DarkGray

Write-Host "`n3. Rapport JSON:" -ForegroundColor Green
Write-Host "   `$ safety check --json" -ForegroundColor Gray

################################################################################

Write-Host "`n`n"
Write-Host "//// ÉTAPE 10 : NETTOYER L'ENVIRONNEMENT ////" -ForegroundColor Yellow

Write-Host "`n1. Arrêter les services:" -ForegroundColor Green
Write-Host "   `$ docker-compose down" -ForegroundColor Gray
Write-Host "   Résultat: Les conteneurs s'arrêtent" -ForegroundColor DarkGray

Write-Host "`n2. Arrêter complètement (avec volumes):" -ForegroundColor Green
Write-Host "   `$ docker-compose down -v" -ForegroundColor Gray
Write-Host "   Résultat: Les conteneurs et volumes sont supprimés" -ForegroundColor DarkGray

Write-Host "`n3. Supprimer l'image Docker:" -ForegroundColor Green
Write-Host "   `$ docker rmi vulnerable-app:latest" -ForegroundColor Gray
Write-Host "   Résultat: L'image est supprimée (~500 MB libérés)" -ForegroundColor DarkGray

Write-Host "`n4. Nettoyer tout (ATTENTION!):" -ForegroundColor Green
Write-Host "   `$ docker system prune -a" -ForegroundColor Gray
Write-Host "   Résultat: Supprime TOUS les conteneurs/images inutilisés" -ForegroundColor DarkGray

################################################################################

Write-Host "`n`n"
Write-Host "//// RÉSUMÉ DES RÉSULTATS ATTENDUS ////" -ForegroundColor Yellow

Write-Host "`n✅ CHECKLIST DE VALIDATION:`n" -ForegroundColor Green

$checklist = @(
    @{ text = "App répond sur http://localhost:5000"; status = "❓" },
    @{ text = "Page d'accueil affiche le titre"; status = "❓" },
    @{ text = "SQL Injection retourne tous les users"; status = "❓" },
    @{ text = "SQL Injection affiche password123"; status = "❓" },
    @{ text = "XSS avec <script> dans le HTML"; status = "❓" },
    @{ text = "Trivy détecte 4-6 vulnérabilités"; status = "❓" },
    @{ text = "Safety détecte au moins 1 problème"; status = "❓" },
    @{ text = "docker-compose down nettoie tout"; status = "❓" },
    @{ text = "Pas d'erreurs dans docker logs"; status = "❓" }
)

foreach ($item in $checklist) {
    Write-Host "  $($item.text)" -ForegroundColor White
    Write-Host "     Statut: " -NoNewline -ForegroundColor Gray
    Write-Host "$($item.status)" -ForegroundColor Yellow
}

Write-Host "`n"
Write-Host "═══════════════════════════════════════════════════════" -ForegroundColor Cyan
Write-Host "Guide Complet Terminé!" -ForegroundColor Green
Write-Host "═══════════════════════════════════════════════════════" -ForegroundColor Cyan

Write-Host "`nProchaines étapes:" -ForegroundColor Yellow
Write-Host "1. Initialiser Git: git init && git add . && git commit -m 'Initial commit'" -ForegroundColor Gray
Write-Host "2. Pousser vers GitHub et voir le pipeline en action" -ForegroundColor Gray
Write-Host "3. Fixer progressivement les vulnérabilités trouvées" -ForegroundColor Gray
Write-Host "4. Ajouter un SOC (Elasticsearch + Logstash + Kibana) quand prêt" -ForegroundColor Gray

Write-Host "`n"
