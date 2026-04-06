# 🚀 Projet DevSecOps Complet - Pour Débuter

Un projet complet de Pipeline DevSecOps avec une application intentionnellement vulnérable pour apprendre et tester.

## 📋 Vue d'ensemble

- **Application** : Flask avec SQL Injection et XSS volontaires
- **Conteneurisation** : Docker
- **CI/CD** : GitHub Actions
- **Scans de sécurité** : Trivy, Safety, TruffleHog
- **Architecture** : Extensible pour ajouter un SOC (Elasticsearch, Logstash, Kibana)

---

## 📁 Structure du Projet

```
devsecops/
├── app/
│   ├── app.py                 # Application Flask vulnérable
│   ├── requirements.txt        # Dépendances Python
│   └── Dockerfile             # Image Docker
├── .github/
│   └── workflows/
│       └── ci.yml             # Pipeline GitHub Actions
├── docker-compose.yml         # Services Docker (app + SOC futur)
├── .trivyignore              # Vulnérabilités à ignorer (Trivy)
├── .gitignore                # Fichiers à ignorer
└── README.md                 # Ce fichier
```

---

## 🔧 Installation & Exécution

### 1️⃣ Prérequis

Installez sur votre machine :
- **Git** : https://git-scm.com/
- **Docker Desktop** : https://www.docker.com/products/docker-desktop
- **Python** (si tests hors conteneur) : https://www.python.org/

Vérifiez l'installation :
```bash
docker --version
git --version
```

### 2️⃣ Cloner ou télécharger le projet

```bash
# Cloner le projet depuis Git
git clone <votre-repo-url>
cd DevSecOps

# OU créer les fichiers manuellement selon la structure
```

### 3️⃣ Tester le projet localement

#### **Build de l'image Docker**
```bash
docker build -t vulnerable-app:latest ./app
```

#### **Lancer l'application avec docker-compose**
```bash
docker-compose up -d
```

L'application démarre sur `http://localhost:5000`

#### **Vérifier que l'app répond**
```bash
curl http://localhost:5000
```

#### **Arrêter l'application**
```bash
docker-compose down
```

---

## 🔍 Tester les Vulnérabilités

### 1. **Injection SQL** (SQL Injection)

Explorez la faille dans la recherche :

```bash
# Recherche normale
curl "http://localhost:5000/search?query=admin"

# Injection SQL simple - retourne TOUS les utilisateurs
curl "http://localhost:5000/search?query=admin' OR '1'='1"

# Injection SQL avancée
curl "http://localhost:5000/search?query=' UNION SELECT 1,2,3,4 -- "
```

**Résultat attendu** : Voir les mots de passe des autres utilisateurs ! 🔓

### 2. **Cross-Site Scripting (XSS)**

Injectez du JavaScript :

```bash
# Injection XSS simple
curl "http://localhost:5000/reflect?param=<script>alert('XSS')</script>"

# Plus complexe (vol de session)
curl "http://localhost:5000/reflect?param=<img src=x onerror=\"console.log('XSS Works!')\">"
```

**Résultat attendu** : Le JavaScript s'affiche dans la réponse HTML

### 3. **Accès à la base de données**

```bash
# Afficher tous les utilisateurs
curl "http://localhost:5000/search?query=%"

# Voir uniquement les passwords
curl "http://localhost:5000/search?query=' OR username LIKE '%"
```

---

## 🛡️ Exécuter les Scans de Sécurité

### 1. **Trivy** (Scan d'image Docker)

```bash
# Installer Trivy (si pas déjà installé)
# Windows : via Chocolatey ou télécharger depuis https://github.com/aquasecurity/trivy

# Scanner l'image
docker run --rm -v /var/run/docker.sock:/var/run/docker.sock \
  aquasecurity/trivy image --severity HIGH,CRITICAL vulnerable-app:latest

# Avec rapport au format JSON
docker run --rm -v /var/run/docker.sock:/var/run/docker.sock \
  aquasecurity/trivy image --format json --output report.json vulnerable-app:latest
```

### 2. **Safety** (Scan des dépendances Python)

```bash
# Installer Safety
pip install safety

# Scanner les dépendances
cd app
safety check

# Rapport JSON
safety check --json > safety_report.json
```

### 3. **TruffleHog** (Détection de secrets)

```bash
# Installer TruffleHog
pip install truffleHog

# Scanner le projet
truffleHog filesystem .

# Chercher des patterns spécifiques
truffleHog filesystem . --only-verified
```

---

## 📊 Résultats Attendus des Scans

| Outil | Vulnérabilités | Raison |
|-------|-----------------|--------|
| **Trivy** | 4-6 CVE | Image Python 3.9 + Flask 2.3 ancien |
| **Safety** | 1-3 problèmes | Dépendances Python anciennes |
| **TruffleHog** | Aucune | Pas de vrais secrets |

---

## ▶️ Pipeline GitHub Actions

Le pipeline s'exécute automatiquement :
- À chaque **push** sur `main` ou `develop`
- À chaque **pull request**

### Etapes du pipeline :
1. ✅ Clone le code
2. 🐍 Configure Python
3. 🔑 TruffleHog : Détecte les secrets
4. 📦 Safety : Scanne les dépendances
5. 🐳 Docker Build : Construit l'image
6. 🛡️ Trivy : Scanne l'image
7. 📋 Rapport final

**Important** : Le pipeline NE BLOQUE PAS (`exit-code: 0`) pour permettre le déploiement même avec vulnérabilités = comportement intentionnel pour la démo.

### Vérifier les résultats

Allez sur votre repo GitHub → **Actions** → Cliquez sur le workflow le plus récent

---

## 🏗️ Architecture : Préparer pour un SOC

### État actuel (sans SOC)

```
┌─────────────────┐
│  Vulnerable App │
│   (Flask)       │
└─────────────────┘
```

### État futur (avec SOC - ELK Stack)

```
┌─────────────────┐
│  Vulnerable App │◄──────┐ Logs + Alertes
│   (Flask)       │       │
└─────────────────┘       │
                      ┌───▼────────┐
                      │  Logstash  │
                      └───┬────────┘
                          │
                      ┌───▼──────────┐
                      │ Elasticsearch│
                      └───┬──────────┘
                          │
                      ┌───▼────────┐
                      │   Kibana   │ ◄─── Dashboard
                      └────────────┘
```

---

## 🔗 Ajouter un SOC Plus Tard - Checklist

Quand vous serez prêt(e), vous ferez :

1. **Décommenter la section SOC** dans `docker-compose.yml`
   - Elasticsearch (base de données)
   - Logstash (traitement des logs)
   - Kibana (visualisation)

2. **Configurer les logs de l'app**
   - Ajouter un driver Docker pour envoyer les logs à Logstash
   - Configurer `app.py` pour envoyer les événements au SOC

3. **Créer des alertes**
   - Détection automatique d'injections SQL
   - Alertes sur les erreurs 500
   - Notifications sur tentatives de hacking

4. **Dashboard Kibana**
   - Visualiser les tentatives d'attaque
   - Metriques en temps réel
   - Historique des incidents

5. **Tests de charge & Monitoring**
   - Tests avec `Apache JMeter` ou `k6`
   - Monitoring avec `Prometheus` + `Grafana`

---

## ✅ Checklist de Validation

Avant de considérer le projet terminé, vérifiez :

- [ ] App démarre sur `http://localhost:5000` ✅
- [ ] Accès à la page d'accueil (`/`) ✅
- [ ] SQL Injection fonctionne (voir les 2 passwords) ✅
- [ ] XSS fonctionne (script exécuté dans la page) ✅
- [ ] Trivy détecte au moins 3 vulnérabilités ✅
- [ ] Safety détecte au moins 1 problème ✅
- [ ] GitHub Actions s'exécute sans erreur 🔄
- [ ] `docker-compose down` nettoie tout ✅
- [ ] `.gitignore` ignore les `.db` et `__pycache__` ✅

---

## 🚨 Erreurs Courantes & Solutions

| Erreur | Cause | Solution |
|--------|-------|----------|
| `Port 5000 already in use` | App déjà lancée | `docker-compose down` puis relancer |
| `Cannot find module 'Flask'` | Dépendances manquantes | `pip install -r app/requirements.txt` |
| `ERROR: compose file does not exist` | Pas au bon chemin | `cd` au dossier racine du projet |
| `Docker daemon not running` | Docker Desktop éteint | Ouvrir Docker Desktop |

---

## 📚 Ressources Utiles

- **Trivy Docs** : https://aquasecurity.github.io/trivy/
- **Safety Docs** : https://safetycli.readthedocs.io/
- **TruffleHog** : https://github.com/trufflesecurity/truffleHog
- **OWASP Top 10** : https://owasp.org/www-project-top-ten/
- **Flask Security** : https://flask.palletsprojects.com/

---

## 🎓 Pour Apprendre

Ce projet montre :
- ✅ Pipeline DevOps complet
- ✅ Automatisation des scans de sécurité
- ✅ Vulnérabilités réelles et comment les exploiter
- ✅ Architecture cloud-ready (extensible pour SOC)
- ✅ Bonnes pratiques CI/CD

**Prochaine étape** : Fixer les vulnérabilités et voir comment le scan les détecte ! 🛠️

---

## 💬 Questions ?

- Consultez les commentaires en français dans les fichiers
- Testez les commandes une par une
- Lisez les logs Docker : `docker logs devsecops-vulnerable-app`

---

**Auteur** : Projet DevSecOps pour débuter  
**Date** : 2026  
**Niveau** : Débutant ✨
