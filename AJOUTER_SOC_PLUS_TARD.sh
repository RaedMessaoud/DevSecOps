#!/bin/bash
# ou cmd.exe sous Windows

################################################################################
# GUIDE AJOUTER UN SOC (Security Operations Center) PLUS TARD
# Architecture ELK Stack (Elasticsearch, Logstash, Kibana)
################################################################################

echo "
╔════════════════════════════════════════════════════════════════╗
║  Comment Ajouter un SOC - 5 Étapes Simples                   ║
║  (Quand vous serez prêt(e))                                   ║
╚════════════════════════════════════════════════════════════════╝
"

################################################################################
# ÉTAPE 1 : Décommenter la section SOC dans docker-compose.yml
################################################################################

echo "
ÉTAPE 1: Décommenter le SOC dans docker-compose.yml
────────────────────────────────────────────────────────

Dans le fichier docker-compose.yml, vous trouverez cette section commentée:

    # elasticsearch:
    #   image: docker.elastic.co/elasticsearch/elasticsearch:7.14.0
    #   environment:
    #     - discovery.type=single-node
    #   ports:
    #     - \"9200:9200\"
    #   networks:
    #     - devsecops-network
    #
    # logstash:
    #   image: docker.elastic.co/logstash/logstash:7.14.0
    #   ports:
    #     - \"5000:5000\"
    #   networks:
    #     - devsecops-network
    #
    # kibana:
    #   image: docker.elastic.co/kibana/kibana:7.14.0
    #   ports:
    #     - \"5601:5601\"
    #   networks:
    #     - devsecops-network

ACTION:
1. Ouvrir docker-compose.yml
2. Supprimer les # (dé-commenter)
3. Sauvegarder

Résultat: 3 nouveaux services prêts à se lancer!
"

################################################################################
# ÉTAPE 2 : Créer le fichier logstash.conf
################################################################################

echo "
ÉTAPE 2: Créer la configuration Logstash
──────────────────────────────────────────

Créer un fichier: logstash.conf à la racine du projet

Contenu:
────────
input {
  http {
    port => 5000
    codec => json
  }
}

filter {
  # Détecter les injections SQL
  if [request] =~ /('|;|--|UNION|SELECT|DROP|INSERT)/ {
    mutate {
      add_field => { \"[alert]\" => \"Possible SQL Injection\" }
      add_field => { \"[severity]\" => \"HIGH\" }
    }
  }

  # Détecter les XSS
  if [request] =~ /(script|onerror|onclick|<>)/ {
    mutate {
      add_field => { \"[alert]\" => \"Possible XSS Attack\" }
      add_field => { \"[severity]\" => \"HIGH\" }
    }
  }
}

output {
  elasticsearch {
    hosts => [\"elasticsearch:9200\"]
    index => \"devsecops-%{+YYYY.MM.dd}\"
  }

  if [alert] {
    stdout { codec => rubydebug }
  }
}
────────────────────────────────────────

ACTION:
1. Créer le fichier logstash.conf
2. Copier le contenu ci-dessus
3. Sauvegarder
"

################################################################################
# ÉTAPE 3 : Configurer l'app pour envoyer les logs
################################################################################

echo "
ÉTAPE 3: Envoyer les logs depuis l'app vers Logstash
────────────────────────────────────────────────────

Modifier app.py pour envoyer les logs:

    import logging
    import requests
    from logging.handlers import HTTPHandler

    # Configurer l'envoi vers Logstash
    http_handler = HTTPHandler('logstash:5000', '/logs', method='POST')
    logger = logging.getLogger()
    logger.addHandler(http_handler)

    @app.route('/search')
    def search():
        query = request.args.get('query', '')
        logger.info({
            'endpoint': '/search',
            'query': query,
            'client_ip': request.remote_addr
        })
        # ... rest du code

ACTION:
1. Ajouter l'import HTTPHandler dans app.py
2. Configurer le logger au démarrage
3. Logger avant chaque action importante
4. Redéployer avec docker build/compose up

RÉSULTAT:
- Chaque requête suspecte est loggée
- Logstash filtre et détecte les attaques
- Elasticsearch stocke les logs
"

################################################################################
# ÉTAPE 4 : Vérifier Kibana
################################################################################

echo "
ÉTAPE 4: Accéder au SOC via Kibana
────────────────────────────────────

Une fois tout en place:

1. Lancer les services:
   $ docker-compose up -d

2. Attendre 30-60 secondes

3. Ouvrir Kibana:
   http://localhost:5601

4. Créer un Index Pattern:
   - Management > Index Patterns
   - Créer un nouveau pattern: devsecops-*
   - Time Field: @timestamp

5. Aller au Dashboard:
   - Discover > Voir les logs en temps réel

6. Chercher les attaques:
   - Filtrer sur [alert] = 'Possible SQL Injection'
   - Voir les attaques détectées

RÉSULTAT ATTENDU:
- Chaque tentative d'attaque SQL → enregistrée
- Chaque XSS → détectée et alertée
- Dashboard temps réel avec graphiques
"

################################################################################
# ÉTAPE 5 : Ajouter des alertes automatiques
################################################################################

echo "
ÉTAPE 5: Alertes Automatiques (optionnel)
──────────────────────────────────────────

Pour recevoir des notifications quand une attaque a lieu:

1. Installer Elastalert:
   $ pip install elastalert2

2. Créer un fichier: sql_injection_alert.yml
   ──────────────────────────────────
   name: SQL Injection Detection
   type: any
   index: devsecops-*
   alert:
     - debug

   filter:
   - query:
       query_string:
         query: '\"Possible SQL Injection\"'

   alert_text: |
     SQL Injection attempt detected!
     Query: {query}
     Time: {timestamp}
   ──────────────────────────────────

3. Lancer Elastalert:
   $ elastalert --config elastalert.yml

4. Optionnel - Intégrer Slack/Email:
   - Ajouter slack_webhook_url dans la config
   - Recevoir des alertes en temps réel

RÉSULTAT:
- Notification immédiate lors d'une attaque
- Logs centralisés
- Audit trail complet
"

################################################################################
# ARCHITECTURE FINALE AVEC SOC
################################################################################

echo "
ARCHITECTURE FINALE - Comment ça fonctionne
─────────────────────────────────────────────

┌──────────────────────────────────────────────────────────┐
│                   FLUX DE DONNÉES                        │
└──────────────────────────────────────────────────────────┘

1. Utilisateur (attaquant ou non):
   curl \"http://localhost:5000/search?query=admin' OR '1'='1\"
        ↓

2. Flask App (app.py):
   - Exécute la requête
   - Logger.info() envoie l'event
        ↓

3. Logstash (logstash.conf):
   - Reçoit l'event via HTTP
   - Filtre et détecte l'injection SQL
   - Ajoute un tag [alert]: \"Possible SQL Injection\"
   - Envoie vers Elasticsearch
        ↓

4. Elasticsearch:
   - Stocke l'index \"devsecops-2026.04.06\"
   - Index disponible instantanément
        ↓

5. Kibana (Dashboard):
   - Affiche les logs en temps réel
   - Graphiques des attaques
   - Alertes visuelles
        ↓

6. Elastalert (optionnel):
   - Détecte les patterns d'attaque
   - Envoie Slack/Email
   - Crée des incidents automatiques

─────────────────────────────────────────────────────────
"

################################################################################
# CHECKLIST AVANT D'AJOUTER LE SOC
################################################################################

echo "
CHECKLIST - Êtes-vous prêt(e) ?
───────────────────────────────

[ ] J'ai compris l'injection SQL du projet
[ ] J'ai testé le XSS
[ ] Trivy/Safety détectent bien les vulnérabilités
[ ] Je sais builder/lancer l'app
[ ] Je sais naviguer dans Docker
[ ] J'ai une ID Docker Hub (optionnel)
[ ] J'ai ~2GB d'espace disque libre pour ELK
[ ] Je suis prêt(e) à attendre le démarrage d'Elasticsearch (~30s)

Si tout est coché, vous êtes prêt(e) à ajouter le SOC!
"

################################################################################
# RESSOURCES
################################################################################

echo "
RESSOURCES UTILES
──────────────────

📚 Documentation:
   - Elasticsearch: https://www.elastic.co/guide/en/elasticsearch/reference/7.14/index.html
   - Logstash: https://www.elastic.co/guide/en/logstash/7.14/index.html
   - Kibana: https://www.elastic.co/guide/en/kibana/7.14/index.html

🔧 Configuration:
   - Grok Patterns (Logstash): https://www.elastic.co/guide/en/logstash/current/grok.html
   - Query DSL: https://www.elastic.co/guide/en/elasticsearch/reference/current/query-dsl.html

🚀 Alternatives au SOC:
   - Splunk (payant mais puissant)
   - Sumologic
   - Datadog
   - New Relic

💡 Prochaines étapes avancées:
   - ML dans Kibana pour détection d'anomalies
   - SIEM Wazuh + ELK
   - Automatisation avec Ansible
"

################################################################################
# RÉSUMÉ TEMPS ESTIMÉ
################################################################################

echo "
⏱️  CHRONOLOGIE ESTIMÉE
──────────────────────

Actuellement (sans SOC):
   - Build: 2-3 min
   - Tests: 5-10 min
   - Scans: 5-10 min
   TOTAL: ~20 minutes

Avec SOC (phase 1):
   - Config Logstash: 10 min
   - Décommenter services: 2 min
   - docker-compose up: 2 min
   - Elasticsearch start: 30-60 sec
   - Kibana index setup: 3 min
   TOTAL: ~20 minutes supplémentaires

Avec alertes (phase 2):
   - Elastalert setup: 10 min
   - Config alertes: 10 min
   - Test Slack integration: 5 min
   TOTAL: 25 minutes supplémentaires

INVESTISSEMENT TOTAL: ~65 minutes pour un SOC complet et fonctionnel!
"

################################################################################
################################################################################
