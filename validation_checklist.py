#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Checklist de Validation du Projet DevSecOps
Script Python pour vérifier que tout fonctionne
"""

import subprocess
import requests
import sys
from datetime import datetime

def print_header():
    print("\n" + "="*60)
    print("  ✅ CHECKLIST DE VALIDATION - DevSecOps Complet")
    print("="*60 + "\n")

def print_section(title):
    print(f"\n{'─'*60}")
    print(f"  {title}")
    print('─'*60)

def check_status(check_name: str, result: bool, details: str = ""):
    status = "✅ PASS" if result else "❌ FAIL"
    print(f"  {status} - {check_name}")
    if details:
        print(f"      └─ {details}")

def check_docker_installed():
    """Vérifier que Docker est installé"""
    try:
        result = subprocess.run(['docker', '--version'], capture_output=True, text=True)
        version = result.stdout.strip()
        check_status("Docker installé", result.returncode == 0, version)
        return result.returncode == 0
    except FileNotFoundError:
        check_status("Docker installé", False, "Docker non trouvé dans le PATH")
        return False

def check_docker_running():
    """Vérifier que Docker tourne"""
    try:
        result = subprocess.run(['docker', 'ps'], capture_output=True, text=True)
        check_status("Docker daemon actif", result.returncode == 0)
        return result.returncode == 0
    except:
        check_status("Docker daemon actif", False, "Erreur de communication")
        return False

def check_app_running():
    """Vérifier que l'app répond"""
    try:
        response = requests.get('http://localhost:5000', timeout=5)
        check_status("App sur port 5000", response.status_code == 200, f"HTTP {response.status_code}")
        return response.status_code == 200
    except requests.exceptions.ConnectionError:
        check_status("App sur port 5000", False, "Port fermé ou service arrêté")
        return False
    except Exception as e:
        check_status("App sur port 5000", False, str(e))
        return False

def check_health_endpoint():
    """Vérifier le health check"""
    try:
        response = requests.get('http://localhost:5000/health', timeout=5)
        check_status("Endpoint /health", response.status_code == 200, f"HTTP {response.status_code}")
        return response.status_code == 200
    except:
        check_status("Endpoint /health", False, "Non accessible")
        return False

def check_sql_injection():
    """Vérifier la SQL Injection"""
    try:
        # Requête normale
        response1 = requests.get('http://localhost:5000/search?query=admin', timeout=5)
        
        # Injection SQL
        response2 = requests.get("http://localhost:5000/search?query=admin' OR '1'='1", timeout=5)
        
        # Vérifier que l'injection retourne plus de résultats
        has_injection = len(response2.text) > len(response1.text)
        has_password = 'password123' in response2.text or 'user456' in response2.text
        
        check_status("SQL Injection détectée", has_injection and has_password, 
                    "Requête injectée retourne les passwords")
        return has_injection and has_password
    except Exception as e:
        check_status("SQL Injection détectée", False, str(e))
        return False

def check_xss():
    """Vérifier le XSS"""
    try:
        response = requests.get("http://localhost:5000/reflect?param=<script>test</script>", timeout=5)
        has_xss = '<script>' in response.text
        
        check_status("XSS vulnérable", has_xss, "Code <script> non échappé")
        return has_xss
    except Exception as e:
        check_status("XSS vulnérable", False, str(e))
        return False

def check_docker_image():
    """Vérifier que l'image Docker existe"""
    try:
        result = subprocess.run(['docker', 'images', '--quiet', 'vulnerable-app:latest'], 
                              capture_output=True, text=True)
        has_image = result.stdout.strip() != ""
        check_status("Image Docker créée", has_image, "vulnerable-app:latest")
        return has_image
    except:
        check_status("Image Docker créée", False, "Erreur docker images")
        return False

def check_files_exist():
    """Vérifier que tous les fichiers existent"""
    import os
    
    files = [
        ('app/app.py', 'Application principale'),
        ('app/requirements.txt', 'Dépendances Python'),
        ('app/Dockerfile', 'Dockerfile'),
        ('docker-compose.yml', 'Docker Compose'),
        ('.github/workflows/ci.yml', 'Pipeline GitHub Actions'),
        ('.trivyignore', '.trivyignore'),
        ('.gitignore', '.gitignore'),
        ('README.md', 'Documentation'),
    ]
    
    all_exist = True
    for filepath, description in files:
        exists = os.path.exists(filepath)
        check_status(f"Fichier: {description}", exists, filepath)
        all_exist = all_exist and exists
    
    return all_exist

def check_container_running():
    """Vérifier que le conteneur tourne"""
    try:
        result = subprocess.run(['docker', 'ps', '--quiet', '--filter', 'name=devsecops-vulnerable-app'], 
                              capture_output=True, text=True)
        running = result.stdout.strip() != ""
        check_status("Conteneur actif", running, "devsecops-vulnerable-app")
        return running
    except:
        check_status("Conteneur actif", False, "Erreur docker ps")
        return False

def print_summary(results):
    """Afficher le résumé"""
    print_section("RÉSUMÉ FINAL")
    
    passed = sum(1 for v in results.values() if v)
    total = len(results)
    percentage = (passed / total) * 100
    
    print(f"\n  Tests réussis: {passed}/{total} ({percentage:.1f}%)")
    
    if percentage == 100:
        print("\n  🎉 EXCELLENT! Tout fonctionne parfaitement!")
        print("  ✅ Le projet DevSecOps est prêt à être utilisé")
    elif percentage >= 80:
        print("\n  ✅ Bon! La plupart des tests passent")
        print("  📝 Vérifiez les points en ❌ ci-dessus")
    elif percentage >= 50:
        print("\n  ⚠️  Plusieurs tests échouent")
        print("  🔧 Vérifiez l'installation et les configurations")
    else:
        print("\n  ❌ Plusieurs points non fonctionnels")
        print("  🚨 Consultez le README.md pour les dépannages")
    
    return percentage

def print_next_steps():
    """Étapes suivantes"""
    print_section("PROCHAINES ÉTAPES")
    
    print("""
  1. 🔍 Exécuter les scans de sécurité:
     • Trivy: docker run --rm -v /var/run/docker.sock:/var/run/docker.sock aquasecurity/trivy image vulnerable-app:latest
     • Safety: pip install safety && cd app && safety check
  
  2. 📤 Initialiser Git et pusher vers GitHub:
     • git init
     • git add .
     • git commit -m "Initial commit: DevSecOps project"
     • git remote add origin <votre-repo-url>
     • git push -u origin main
  
  3. ⚙️ Ajouter un SOC plus tard:
     • Lire le fichier AJOUTER_SOC_PLUS_TARD.sh
     • Décommenter la section SOC dans docker-compose.yml
     • Créer logstash.conf
  
  4. 🛠️ Fixer les vulnérabilités:
     • Corriger l'injection SQL avec des prepared statements
     • Ajouter l'échappement HTML pour le XSS
     • Mettre à jour les dépendances Python
  
  5. 📊 Consulter la documentation:
     • README.md: Guide général
     • COMMANDES_COMPLET.ps1: Toutes les commandes détaillées
     • Fichiers .py: Commentaires en français
    """)

def main():
    print_header()
    
    # Section 1: Installation
    print_section("1️⃣  VÉRIFICATION DE L'INSTALLATION")
    results = {}
    results['Docker installé'] = check_docker_installed()
    results['Docker daemon'] = check_docker_running()
    results['Fichiers projet'] = check_files_exist()
    results['Image Docker'] = check_docker_image()
    
    # Section 2: Application
    print_section("2️⃣  VÉRIFICATION DE L'APPLICATION")
    results['App port 5000'] = check_app_running()
    results['Health endpoint'] = check_health_endpoint()
    results['Conteneur actif'] = check_container_running()
    
    # Section 3: Vulnérabilités
    print_section("3️⃣  VÉRIFICATION DES VULNÉRABILITÉS")
    results['SQL Injection'] = check_sql_injection()
    results['XSS Vulnérable'] = check_xss()
    
    # Résumé
    percentage = print_summary(results)
    
    # Prochaines étapes
    print_next_steps()
    
    print_section("INFORMATIONS SUPPLÉMENTAIRES")
    print(f"\n  Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"  Plateforme: DevSecOps Débutant")
    print(f"  Version: 1.0")
    print(f"  Status: {'✅ PRÊT À L\'USAGE' if percentage == 100 else '⚠️ À VÉRIFIER'}\n")
    
    # Retour de code
    return 0 if percentage >= 80 else 1

if __name__ == "__main__":
    sys.exit(main())
