#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Application Flask volontairement vulnérable pour DevSecOps
Cette application contient des vulnérabilités de sécurité intentionnelles
pour tester les outils de scan et comprendre les risques.
"""

from flask import Flask, request, render_template_string
import sqlite3
import os

app = Flask(__name__)

# Initialiser la base de données SQLite
import tempfile
DB_PATH = os.path.join(tempfile.gettempdir(), 'vulnerable.db')

def init_db():
    """Initialiser la base de données avec des données de test"""
    if not os.path.exists(DB_PATH):
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        # Créer une table utilisateurs simple
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY,
                username TEXT,
                password TEXT,
                email TEXT
            )
        ''')
        # Ajouter des données de test
        cursor.execute("INSERT INTO users (username, password, email) VALUES (?, ?, ?)",
                      ('admin', 'password123', 'admin@example.com'))
        cursor.execute("INSERT INTO users (username, password, email) VALUES (?, ?, ?)",
                      ('user', 'user456', 'user@example.com'))
        conn.commit()
        conn.close()

init_db()

@app.route('/')
def index():
    """Page d'accueil simple"""
    return render_template_string('''
    <html>
    <head>
        <title>Application Vulnérable DevSecOps</title>
        <style>
            body { font-family: Arial, sans-serif; margin: 20px; }
            h1 { color: #d32f2f; }
            code { background: #f5f5f5; padding: 2px 5px; }
        </style>
    </head>
    <body>
        <h1>⚠️ Application Vulnérable DevSecOps</h1>
        <p>Cette application contient des vulnérabilités intentionnelles pour la formation.</p>
        <h2>Endpoints disponibles :</h2>
        <ul>
            <li><code>/search?query=...</code> - Injection SQL vulnérable</li>
            <li><code>/reflect?param=...</code> - XSS vulnérable</li>
            <li><code>/health</code> - Health check</li>
        </ul>
    </body>
    </html>
    ''')

@app.route('/search')
def search():
    """
    VULNÉRABILITÉ : Injection SQL
    Cette endpoint accepte un paramètre 'query' et l'insère directement dans une requête SQL
    sans validation ni utilisation de requêtes paramétrées.
    
    ⚠️ DANGER : Un attaquant peut injecter du code SQL arbitraire
    Exemple : /search?query=admin' OR '1'='1
    
    Pour l'exploiter :
    curl "http://localhost:5000/search?query=admin' OR '1'='1"
    """
    query = request.args.get('query', '')
    
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        
        # ⚠️ VULNÉRABLE : Concaténation directe de l'input utilisateur
        # Ceci permet une injection SQL
        sql_query = f"SELECT * FROM users WHERE username LIKE '%{query}%'"
        
        cursor.execute(sql_query)
        results = cursor.fetchall()
        conn.close()
        
        # Afficher les résultats
        result_html = f"<h2>Résultats pour : {query}</h2>"
        if results:
            result_html += "<table border='1'><tr><th>ID</th><th>Username</th><th>Password</th><th>Email</th></tr>"
            for row in results:
                result_html += f"<tr><td>{row[0]}</td><td>{row[1]}</td><td>{row[2]}</td><td>{row[3]}</td></tr>"
            result_html += "</table>"
        else:
            result_html += "<p>Aucun résultat</p>"
            
        return render_template_string(result_html)
        
    except Exception as e:
        # ⚠️ VULNÉRABLE : Afficher les erreurs SQL détaillées (information disclosure)
        return f"<h2>Erreur</h2><p>{str(e)}</p>"

@app.route('/reflect')
def reflect():
    """
    VULNÉRABILITÉ : Cross-Site Scripting (XSS) Réfléchi
    Cette endpoint retourne directement le paramètre 'param' sans validation.
    
    ⚠️ DANGER : Un attaquant peut injecter du JavaScript arbitraire
    Exemple : /reflect?param=<script>alert('XSS')</script>
    
    Pour l'exploiter :
    curl "http://localhost:5000/reflect?param=<script>alert('XSS')</script>"
    """
    param = request.args.get('param', 'Pas de paramètre')
    
    # ⚠️ VULNÉRABLE : Pas d'échappement HTML, direct dans la réponse
    html = f"""
    <html>
    <body>
        <h1>Réflexion</h1>
        <p>Votre paramètre : {param}</p>
    </body>
    </html>
    """
    
    return render_template_string(html)

@app.route('/health')
def health():
    """Health check endpoint"""
    return {'status': 'ok'}, 200

if __name__ == '__main__':
    # ⚠️ VULNÉRABLE : debug=True en production permet l'exécution de code arbitraire
    app.run(host='0.0.0.0', port=5000, debug=True)
