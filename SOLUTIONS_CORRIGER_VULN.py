#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
SOLUTIONS POUR CORRIGER LES VULNÉRABILITÉS
Après avoir compris et exploité les failles, voici comment les fixer.
"""

##############################################################################
# VULNÉRABILITÉ #1 : INJECTION SQL
##############################################################################

"""
PAS BON ❌ (VULNERABLE - Ce qu'il y a actuellement):
──────────────────────────────────────────────────

@app.route('/search')
def search():
    query = request.args.get('query', '')
    
    # ❌ DANGEREUX: Concaténation directe
    sql_query = f"SELECT * FROM users WHERE username LIKE '%{query}%'"
    cursor.execute(sql_query)
    
    
BON ✅ (SÉCURISÉ - À remplacer):
─────────────────────────────────

@app.route('/search')
def search():
    query = request.args.get('query', '')
    
    # ✅ SÉCURISÉ: Utiliser des paramètres liés
    sql_query = "SELECT * FROM users WHERE username LIKE ?"
    cursor.execute(sql_query, (f'%{query}%',))
    

Explications:
  • Le paramètre ? est un placeholder
  • SQLite remplace ? automatiquement
  • Les données utilisateur ne sont jamais exécutées comme du code SQL
  • Même si query = "admin' OR '1'='1", ça sera échappé correctement

Exemple Python SQLite:
  cursor.execute("INSERT INTO users VALUES (?, ?, ?)", (id, name, email))
  cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))
  cursor.execute("DELETE FROM users WHERE username LIKE ?", ('%test%',))
"""

##############################################################################
# VULNÉRABILITÉ #2 : XSS (Cross-Site Scripting)
##############################################################################

"""
PAS BON ❌ (VULNERABLE - Ce qu'il y a actuellement):
──────────────────────────────────────────────────

from flask import render_template_string

@app.route('/reflect')
def reflect():
    param = request.args.get('param', 'Pas de paramètre')
    
    # ❌ DANGEREUX: Pas d'échappement, direct dans le HTML
    html = f"<p>Votre paramètre : {param}</p>"
    return render_template_string(html)


BON ✅ (SÉCURISÉ - À remplacer):
─────────────────────────────────

from flask import render_template_string, escape

@app.route('/reflect')
def reflect():
    param = request.args.get('param', 'Pas de paramètre')
    
    # ✅ SÉCURISÉ: Échapper le HTML avec escape()
    html = f"<p>Votre paramètre : {escape(param)}</p>"
    return render_template_string(html)


Explications:
  • escape() convertit les caractères HTML dangereux:
    < becomes &lt;
    > becomes &gt;
    " becomes &quot;
    ' becomes &#x27;
  • Ainsi <script> devient &lt;script&gt; = du texte, pas du code
  • Pire rien n'est exécuté

Exemple:
  Input: <script>alert('XSS')</script>
  Output: &lt;script&gt;alert('XSS')&lt;/script&gt;
  → Affiche littéralement, n'exécute pas


Alternative avec Jinja2:
──────────────────────

from flask import render_template

@app.route('/reflect')
def reflect():
    param = request.args.get('param', 'Pas de paramètre')
    return render_template('template.html', param=param)

# Dans template.html:
<p>Votre paramètre : {{ param }}</p>

Jinja2 échappe automatiquement par défaut!
"""

##############################################################################
# VULNÉRABILITÉ #3 : DEBUG MODE EN PRODUCTION
##############################################################################

"""
PAS BON ❌ (VULNERABLE - Ce qu'il y a actuellement):
──────────────────────────────────────────────────

if __name__ == '__main__':
    # ❌ DANGEREUX: debug=True permet l'exécution de code arbitraire
    app.run(host='0.0.0.0', port=5000, debug=True)


BON ✅ (SÉCURISÉ - À remplacer):
─────────────────────────────────

if __name__ == '__main__':
    # ✅ SÉCURISÉ: debug=False en production
    app.run(host='0.0.0.0', port=5000, debug=False)

# Ou mieux encore, utiliser une variable d'environnement:
import os

if __name__ == '__main__':
    debug_mode = os.getenv('FLASK_DEBUG', 'False') == 'True'
    app.run(host='0.0.0.0', port=5000, debug=debug_mode)


Explications:
  • debug=True affiche des erreurs détaillées
  • Permet d'accéder à une console Python interactive
  • Les attaquants peuvent exécuter N'IMPORTE QUEL code Python
  • En production: debug=False TOUJOURS
"""

##############################################################################
# VULNÉRABILITÉ #4 : EXPOSITION D'ERREURS (Information Disclosure)
##############################################################################

"""
PAS BON ❌ (VULNERABLE - Ce qu'il y a actuellement):
──────────────────────────────────────────────────

@app.route('/search')
def search():
    try:
        # ... code ...
        cursor.execute(sql_query)
    except Exception as e:
        # ❌ DANGEREUX: Afficher les erreurs en détail
        return f"<h2>Erreur</h2><p>{str(e)}</p>"


Pourquoi c'est dangereux:
  • L'attaquant voit le message d'erreur exact
  • Peut contenir: chemin du fichier, structure de la DB, etc.
  • Aide l'attaquant à comprendre le système


BON ✅ (SÉCURISÉ - À remplacer):
─────────────────────────────────

import logging
logger = logging.getLogger(__name__)

@app.route('/search')
def search():
    try:
        # ... code ...
        cursor.execute(sql_query)
    except Exception as e:
        # ✅ SÉCURISÉ: Logger l'erreur mais afficher un message générique
        logger.error(f"Erreur search: {str(e)}")  # Logs seulement sur le serveur
        return "Erreur dans la recherche. Contactez l'admin.", 500


Bonnes pratiques:
  1. Ne jamais montrer les erreurs techniques aux utilisateurs
  2. Logger en détail côté serveur
  3. Afficher des messages génériques côté client
  4. Envoyer les erreurs à un système de monitoring
"""

##############################################################################
# MISE À JOUR DES DÉPENDANCES
##############################################################################

"""
AVANT ❌ (requirements.txt actuel):
──────────────────────────────────

Flask==2.3.0
Werkzeug==2.3.0
requests==2.28.0


APRÈS ✅ (Versions sécurisées):
───────────────────────────────

Flask==3.0.0        # Version plus récente et patichée
Werkzeug==3.0.0     # Mise à jour automatiquement avec Flask
requests==2.31.0    # Version sécurisée (au moins 2.30+)


Étapes:
  1. cd app
  2. pip install --upgrade flask requests
  3. pip freeze > requirements.txt (pour capturer les versions)
  4. docker build -t vulnerable-app:latest ./app
  5. docker run ... trivy image vulnerable-app:latest
  
Résultat:
  • Beaucoup moins de vulnérabilités
  • Certaines CVE corrigées
  • Application plus stable


⚠️ NOTE: 
  Les vulnérabilités restantes peuvent être acceptables si:
  • Le service n'est pas exposé sur Internet
  • Il existe une mitigation (WAF, filtering, etc.)
  • Le risque est accepté par les stakeholders
  
  Cela va dans le .trivyignore:
"""

##############################################################################
# CONFIGURATION SÉCURISÉE COMPLÈTE
##############################################################################

"""
app.py Sécurisé - Version améliorée:
─────────────────────────────────────

from flask import Flask, request, escape, render_template_string
import sqlite3
import os
import logging

app = Flask(__name__)

# Configuration de logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

DB_PATH = '/tmp/vulnerable.db'

def init_db():
    if not os.path.exists(DB_PATH):
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY,
                username TEXT,
                password TEXT,
                email TEXT
            )
        ''')
        cursor.execute("INSERT INTO users VALUES (1, 'admin', 'hashedpass', 'admin@example.com')")
        cursor.execute("INSERT INTO users VALUES (2, 'user', 'hashedpass', 'user@example.com')")
        conn.commit()
        conn.close()

init_db()

@app.route('/search')
def search():
    query = request.args.get('query', '')
    
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        
        # ✅ FIX #1 : Utiliser des paramètres liés (pas de concaténation)
        sql_query = "SELECT id, username FROM users WHERE username LIKE ?"
        cursor.execute(sql_query, (f'%{query}%',))
        
        results = cursor.fetchall()
        conn.close()
        
        # Construire la réponse
        result_html = f"<h2>Résultats pour : {escape(query)}</h2>"
        if results:
            result_html += "<table border='1'><tr><th>ID</th><th>Username</th></tr>"
            for row in results:
                result_html += f"<tr><td>{row[0]}</td><td>{escape(row[1])}</td></tr>"
            result_html += "</table>"
        else:
            result_html += "<p>Aucun résultat</p>"
        
        return render_template_string(result_html)
        
    except Exception as e:
        # ✅ FIX #2 : Ne pas exposer les erreurs
        logger.error(f"Erreur search: {str(e)}")
        return "Erreur lors de la recherche", 500

@app.route('/reflect')
def reflect():
    param = request.args.get('param', 'Pas de paramètre')
    
    # ✅ FIX #3 : Échapper le HTML
    html = f"""
    <html>
    <body>
        <h1>Réflexion</h1>
        <p>Votre paramètre : {escape(param)}</p>
    </body>
    </html>
    """
    
    return render_template_string(html)

@app.route('/health')
def health():
    return {'status': 'ok'}, 200

if __name__ == '__main__':
    # ✅ FIX #4 : debug=False en production
    debug_mode = os.getenv('FLASK_DEBUG', 'False') == 'True'
    app.run(host='0.0.0.0', port=5000, debug=debug_mode)
"""

##############################################################################
# RÉSUMÉ DES FIXES
##############################################################################

FIXES_SUMMARY = """
╔════════════════════════════════════════════════════════════╗
║              RÉSUMÉ DES CORRECTIONS                       ║
╚════════════════════════════════════════════════════════════╝

Vulnérabilité          | Fix                    | Priorité
───────────────────────┼────────────────────────┼──────────
SQL Injection          | Prepared Statements    | 🔴 CRITIQUE
XSS                   | Escape HTML            | 🔴 CRITIQUE
Debug Mode            | debug=False            | 🔴 CRITIQUE
Info Disclosure       | Logs génériques        | 🟠 HAUTE
Dépendances vieilles  | pip install --upgrade  | 🟠 HAUTE
Pas de HTTPS          | Reverse proxy SSL      | 🟠 HAUTE
Pas d'authentification | Ajouter Auth          | 🟠 HAUTE
Pas de validation     | Valider inputs         | 🟠 HAUTE


Étapes pour déployer les fixes:
─────────────────────────────

1. Modifier app.py (chaque fix ci-dessus)
2. Mettre à jour requirements.txt
3. Rebuild l'image: docker build -t vulnerable-app:latest ./app
4. Relancer: docker-compose down -v && docker-compose up -d
5. Re-scan Trivy: docker run ... trivy image vulnerable-app:latest
6. Vérifier les résultats améliorés

Résultats attendus après les fixes:
───────────────────────────────────

Avant:
  ❌ Trivy: 4-6 vulnérabilités
  ❌ Safety: 1-3 problèmes
  ❌ SQL Injection: 100% fonctionnel
  ❌ XSS: 100% fonctionnel

Après:
  ✅ Trivy: 0-1 vulnérabilités résiduelles
  ✅ Safety: 0 problèmes (ou acceptés)
  ✅ SQL Injection: Impossible
  ✅ XSS: Impossible

Vulnérabilités résiduelles possibles:
  • Dépendances système (Python base image)
  • Problèmes connus mais acceptés
  • Risques atténués par architecture


Commit Git pour les fixes:
──────────────────────────

git add app.py app/requirements.txt
git commit -m "Security: Fix SQL Injection, XSS, and info disclosure

- Use parameterized queries for database
- Escape HTML output
- Disable debug mode in production
- Hide detailed error messages
- Update dependencies to secure versions

Fixes OWASP Top 10 issues:
- A01:2021 Broken Access Control
- A03:2021 Injection (SQL)
- A07:2021 Cross-Site Scripting (XSS)"

git push origin main
"""

print(FIXES_SUMMARY)

##############################################################################
# BONUS : Outils pour vérifier les fixes
##############################################################################

"""
Après avoir appliqué les fixes, vérifier avec:

1. BANDIT (analyse de sécurité Python):
   $ pip install bandit
   $ bandit -r app/app.py
   
2. FLAKE8 (code quality):
   $ pip install flake8
   $ flake8 app/app.py

3. PYTEST (tests de sécurité):
   $ pip install pytest pytest-flask
   
   # Créer test_security.py
   def test_no_sql_injection():
       response = client.get("/search?query=admin' OR '1'='1")
       assert "password" not in response.data
   
   def test_no_xss():
       response = client.get("/reflect?param=<script>test</script>")
       assert "<script>" not in response.data
       assert "&lt;script&gt;" in response.data

4. TRIVY (après rebuild):
   $ docker run --rm -v /var/run/docker.sock:/var/run/docker.sock \
       aquasecurity/trivy image vulnerable-app:latest
"""
