@echo off
REM Script de déploiement et test DevSecOps
REM Windows PowerShell / CMD

echo.
echo ========================================
echo  DevSecOps - Script de Test Complet
echo ========================================
echo.

REM 1. Vérifier Docker
echo [1/7] Vérification de Docker...
docker --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Docker n'est pas installé ou ne s'exécute pas!
    echo Téléchargez Docker Desktop: https://www.docker.com/products/docker-desktop
    pause
    exit /b 1
)
echo OK: Docker est prêt
echo.

REM 2. Build de l'image
echo [2/7] Construction de l'image Docker...
docker build -t vulnerable-app:latest ./app
if %errorlevel% neq 0 (
    echo ERROR: Erreur lors du build
    pause
    exit /b 1
)
echo OK: Image construite
echo.

REM 3. Lancer les services
echo [3/7] Démarrage des services Docker...
docker-compose down -v >nul 2>&1
docker-compose up -d
if %errorlevel% neq 0 (
    echo ERROR: Erreur lors du démarrage
    pause
    exit /b 1
)
echo OK: Services démarrés
echo.

REM 4. Vérifier que l'app répond
echo [4/7] Attente du démarrage de l'application (10 secondes)...
timeout /t 10 /nobreak
curl -s http://localhost:5000 >nul
if %errorlevel% neq 0 (
    echo ERROR: L'application ne répond pas sur le port 5000
    docker logs devsecops-vulnerable-app
    pause
    exit /b 1
)
echo OK: Application accessible sur http://localhost:5000
echo.

REM 5. Tester l'injection SQL
echo [5/7] Test d'Injection SQL...
echo.
echo --- Requête normale ---
curl "http://localhost:5000/search?query=admin"
echo.
echo.
echo --- Injection SQL: "admin' OR '1'='1" ---
curl "http://localhost:5000/search?query=admin' OR '1'='1"
echo.
echo.

REM 6. Tester le XSS
echo [6/7] Test de XSS...
echo.
echo Accès: http://localhost:5000/reflect?param=^<script^>alert^('XSS'^)^</script^>
echo Vérifiez dans le navigateur que le script est dans le HTML
echo.

REM 7. Information finale
echo [7/7] Tests terminés!
echo.
echo ========================================
echo  Prochaines étapes:
echo ========================================
echo.
echo 1. Lancer Trivy (Scanner Docker):
echo    docker run --rm -v /var/run/docker.sock:/var/run/docker.sock ^
echo      aquasecurity/trivy image vulnerable-app:latest
echo.
echo 2. Lancer Safety (Scanner Python):
echo    pip install safety
echo    cd app && safety check
echo.
echo 3. Arrêter les services:
echo    docker-compose down
echo.
echo 4. Consulter les logs:
echo    docker logs devsecops-vulnerable-app
echo.
echo ========================================
echo.
pause
