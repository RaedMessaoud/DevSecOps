#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script pour générer un document Word (.docx) expliquant le projet DevSecOps
Exécution: python generate_docx.py
"""

def create_devsecops_document():
    """Créer un document Word complet avec explications du projet"""
    
    try:
        from docx import Document
        from docx.shared import Inches, Pt, RGBColor
        from docx.enum.text import WD_ALIGN_PARAGRAPH
    except ImportError:
        print("⚠️  python-docx n'est pas installé")
        print("Installation: pip install python-docx")
        print("\nAprès installation, relancez: python generate_docx.py")
        return False

    # Créer un nouveau document
    doc = Document()

    # ========== TITRE ==========
    title = doc.add_heading('Projet DevSecOps Complet', 0)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    subtitle = doc.add_heading('Guide Complet pour Débutants', level=2)
    subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    date_para = doc.add_paragraph('Date: 6 Avril 2026')
    date_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    doc.add_paragraph()

    # ========== TABLE DES MATIÈRES ==========
    doc.add_heading('Table des Matières', level=1)
    toc_items = [
        '1. Vue d\'ensemble du projet',
        '2. Technologies utilisées',
        '3. Architecture générale',
        '4. Structure des fichiers',
        '5. Installation et configuration',
        '6. Démarrage du projet',
        '7. Les 3 vulnérabilités principales',
        '8. Exécution des scans de sécurité',
        '9. Exploitation et démonstration',
        '10. Comment corriger les failles',
        '11. Évolution future (SOC)',
        '12. Checklists et validation',
    ]
    for item in toc_items:
        doc.add_paragraph(item, style='List Bullet')

    doc.add_page_break()

    # ========== SECTION 1 ==========
    doc.add_heading('1. Vue d\'Ensemble du Projet', level=1)
    
    doc.add_heading('Objectif', level=2)
    doc.add_paragraph(
        'Ce projet DevSecOps est une application volontairement vulnérable créée pour '
        'l\'éducation et la formation aux concepts de sécurité informatique et DevOps. '
        'Il permet d\'apprendre:'
    )
    objectives = [
        'Les vulnérabilités web courantes (SQL Injection, XSS)',
        'Comment utiliser les outils de scanning de sécurité',
        'Intégration de la sécurité dans le pipeline CI/CD',
        'Containerisation avec Docker',
        'Automatisation avec GitHub Actions',
    ]
    for obj in objectives:
        doc.add_paragraph(obj, style='List Bullet')

    doc.add_heading('Caractéristiques Principales', level=2)
    features = [
        'Application Flask volontairement vulnérable',
        'Infrastructure Docker complète',
        'Pipeline CI/CD avec GitHub Actions',
        'Scans de sécurité automatiques (Trivy, Safety, TruffleHog)',
        'Architecture extensible pour SOC futur',
        'Documentation complète en français',
    ]
    for feature in features:
        doc.add_paragraph(feature, style='List Bullet')

    doc.add_heading('Niveau et Audience', level=2)
    doc.add_paragraph('Niveau: Débutant absolu (aucune expérience requise)')
    doc.add_paragraph('Durée d\'apprentissage: 2-3 heures')
    doc.add_paragraph('Modèle de déploiement: Local uniquement (Docker)')

    doc.add_page_break()

    # ========== SECTION 2 ==========
    doc.add_heading('2. Technologies Utilisées', level=1)

    doc.add_heading('Backend & Application', level=2)
    backend_table = doc.add_table(rows=4, cols=3)
    backend_table.style = 'Light Grid Accent 1'
    hdr_cells = backend_table.rows[0].cells
    hdr_cells[0].text = 'Technologie'
    hdr_cells[1].text = 'Version'
    hdr_cells[2].text = 'Utilisation'
    
    backend_data = [
        ('Python', '3.9', 'Langage de programmation'),
        ('Flask', '2.3.0', 'Framework web'),
        ('SQLite', '-', 'Base de données'),
    ]
    for i, (tech, version, usage) in enumerate(backend_data, 1):
        row_cells = backend_table.rows[i].cells
        row_cells[0].text = tech
        row_cells[1].text = version
        row_cells[2].text = usage

    doc.add_heading('Containerisation & Orchestration', level=2)
    container_table = doc.add_table(rows=3, cols=3)
    container_table.style = 'Light Grid Accent 1'
    hdr_cells = container_table.rows[0].cells
    hdr_cells[0].text = 'Technologie'
    hdr_cells[1].text = 'Version'
    hdr_cells[2].text = 'Utilisation'
    
    container_data = [
        ('Docker', '20.x+', 'Containerisation des services'),
        ('docker-compose', '1.29+', 'Orchestration locale'),
    ]
    for i, (tech, version, usage) in enumerate(container_data, 1):
        row_cells = container_table.rows[i].cells
        row_cells[0].text = tech
        row_cells[1].text = version
        row_cells[2].text = usage

    doc.add_heading('Sécurité & Scanning', level=2)
    security_table = doc.add_table(rows=4, cols=3)
    security_table.style = 'Light Grid Accent 1'
    hdr_cells = security_table.rows[0].cells
    hdr_cells[0].text = 'Outil'
    hdr_cells[1].text = 'Type'
    hdr_cells[2].text = 'Détection'
    
    security_data = [
        ('Trivy', 'Scanner Docker', 'Vulnérabilités dans les images'),
        ('Safety', 'Scanner Python', 'Dépendances vulnérables'),
        ('TruffleHog', 'Scanner Secrets', 'Clés API et tokens'),
    ]
    for i, (tool, scan_type, detection) in enumerate(security_data, 1):
        row_cells = security_table.rows[i].cells
        row_cells[0].text = tool
        row_cells[1].text = scan_type
        row_cells[2].text = detection

    doc.add_heading('CI/CD & Automatisation', level=2)
    cicd_table = doc.add_table(rows=2, cols=2)
    cicd_table.style = 'Light Grid Accent 1'
    hdr_cells = cicd_table.rows[0].cells
    hdr_cells[0].text = 'Service'
    hdr_cells[1].text = 'Utilisation'
    
    cicd_data = [
        ('GitHub Actions', 'Pipeline CI/CD automatique'),
    ]
    for i, (service, usage) in enumerate(cicd_data, 1):
        row_cells = cicd_table.rows[i].cells
        row_cells[0].text = service
        row_cells[1].text = usage

    doc.add_page_break()

    # ========== SECTION 3 ==========
    doc.add_heading('3. Architecture Générale', level=1)

    doc.add_heading('Phase 1: Architecture Actuelle', level=2)
    doc.add_paragraph('┌────────────────────────┐')
    doc.add_paragraph('│  Vulnerable App        │')
    doc.add_paragraph('│  (Flask + SQLite)      │ → Port 5000')
    doc.add_paragraph('│  (Docker Container)    │')
    doc.add_paragraph('└────────────────────────┘')

    doc.add_heading('Phase 2: Architecture Avec SOC (Futur)', level=2)
    doc.add_paragraph('┌────────────────────────┐')
    doc.add_paragraph('│   Vulnerable App       │')
    doc.add_paragraph('│   (Flask)              │ → Logs')
    doc.add_paragraph('└────────────┬───────────┘')
    doc.add_paragraph('             ↓')
    doc.add_paragraph('┌────────────────────────┐')
    doc.add_paragraph('│   Logstash             │ ← Filtre & process')
    doc.add_paragraph('└────────────┬───────────┘')
    doc.add_paragraph('             ↓')
    doc.add_paragraph('┌────────────────────────┐')
    doc.add_paragraph('│   Elasticsearch        │ ← Base de données')
    doc.add_paragraph('└────────────┬───────────┘')
    doc.add_paragraph('             ↓')
    doc.add_paragraph('┌────────────────────────┐')
    doc.add_paragraph('│   Kibana               │ ← Dashboard')
    doc.add_paragraph('└────────────────────────┘')

    doc.add_page_break()

    # ========== SECTION 4 ==========
    doc.add_heading('4. Structure des Fichiers', level=1)

    doc.add_paragraph('DevSecOps/')
    
    structure_items = [
        ('app/', 'Dossier contenant l\'application Flask'),
        ('  app.py', 'Application principale (180 lignes)'),
        ('  requirements.txt', 'Dépendances Python'),
        ('  Dockerfile', 'Configuration Docker'),
        ('.github/workflows/', 'Pipeline GitHub Actions'),
        ('  ci.yml', 'Workflow du pipeline'),
        ('docker-compose.yml', 'Orchestration des services'),
        ('.gitignore', 'Fichiers à ignorer'),
        ('.trivyignore', 'CVE à ignorer'),
        ('DEMARRAGE_RAPIDE.txt', 'Guide pour impatients (5 min)'),
        ('README.md', 'Documentation générale'),
        ('GUIDE_SIMPLE.txt', '10 phases détaillées'),
        ('SOLUTIONS_CORRIGER_VULN.py', 'Comment corriger les failles'),
        ('AJOUTER_SOC_PLUS_TARD.sh', 'Guide pour ajouter le SOC'),
    ]
    
    for item, description in structure_items:
        doc.add_paragraph(f'{item}: {description}', style='List Bullet')

    doc.add_page_break()

    # ========== SECTION 5 ==========
    doc.add_heading('5. Installation et Configuration', level=1)

    doc.add_heading('Prérequis', level=2)
    requirements = [
        'Docker Desktop installé (https://www.docker.com/products/docker-desktop)',
        'Git installé (https://git-scm.com/)',
        'Python 3.8+ (optionnel, pour les scans)',
        '2 GB d\'espace disque libre',
        'Connection Internet (pour le premier build)',
    ]
    for req in requirements:
        doc.add_paragraph(req, style='List Number')

    doc.add_heading('Étapes d\'Installation', level=2)
    
    doc.add_heading('Étape 1: Vérifier Docker', level=3)
    doc.add_paragraph('Command: docker --version')
    doc.add_paragraph('Expected: Docker version 20.x.x ou supérieur')

    doc.add_heading('Étape 2: Naviguer vers le dossier du projet', level=3)
    doc.add_paragraph('Command: cd C:\\Users\\Messaoud\\Documents\\DevSecOps')

    doc.add_heading('Étape 3: Construire l\'image Docker', level=3)
    doc.add_paragraph('Command: docker build -t vulnerable-app:latest ./app')
    doc.add_paragraph('Duration: 2-5 minutes selon la connexion internet')
    doc.add_paragraph('Result: Image Docker de ~500 MB créée')

    doc.add_heading('Étape 4: Vérifier l\'image', level=3)
    doc.add_paragraph('Command: docker images | grep vulnerable-app')

    doc.add_page_break()

    # ========== SECTION 6 ==========
    doc.add_heading('6. Démarrage du Projet', level=1)

    doc.add_heading('Lancer les Services', level=2)
    doc.add_paragraph('Command: docker-compose up -d')
    doc.add_paragraph('Result: Service "vulnerable-app" démarre sur port 5000')

    doc.add_heading('Vérifier le Statut', level=2)
    doc.add_paragraph('Command: docker ps')
    doc.add_paragraph('Expected: devsecops-vulnerable-app STATUS: Up X seconds')

    doc.add_heading('Accéder à l\'Application', level=2)
    doc.add_paragraph('URL: http://localhost:5000')
    doc.add_paragraph('Expected: Page d\'accueil avec titre "Application Vulnérable DevSecOps"')

    doc.add_heading('Vérifier les Logs', level=2)
    doc.add_paragraph('Command: docker logs devsecops-vulnerable-app')

    doc.add_page_break()

    # ========== SECTION 7 ==========
    doc.add_heading('7. Les 3 Vulnérabilités Principales', level=1)

    doc.add_heading('Vulnérabilité #1: SQL Injection', level=2)
    doc.add_paragraph('Description:', style='Heading 3')
    doc.add_paragraph(
        'L\'application accepte des paramètres utilisateur directement dans les requêtes SQL '
        'sans validation ni utilisation de prepared statements.'
    )
    
    doc.add_paragraph('Exploitation:', style='Heading 3')
    doc.add_paragraph(
        'URL: http://localhost:5000/search?query=admin\' OR \'1\'=\'1'
    )
    
    doc.add_paragraph('Résultat:', style='Heading 3')
    doc.add_paragraph('Affiche TOUS les utilisateurs, y compris leurs mots de passe en clair!')
    
    doc.add_paragraph('Risque:', style='Heading 3')
    doc.add_paragraph('Vol de données sensibles, accès non autorisé aux données')
    
    doc.add_paragraph('OWASP:', style='Heading 3')
    doc.add_paragraph('A03:2021 - Injection')

    doc.add_heading('Vulnérabilité #2: Cross-Site Scripting (XSS)', level=2)
    doc.add_paragraph('Description:', style='Heading 3')
    doc.add_paragraph(
        'L\'application retourne directement les paramètres utilisateur dans le HTML '
        'sans échappement.'
    )
    
    doc.add_paragraph('Exploitation:', style='Heading 3')
    doc.add_paragraph(
        'URL: http://localhost:5000/reflect?param=<script>alert(\'XSS\')</script>'
    )
    
    doc.add_paragraph('Résultat:', style='Heading 3')
    doc.add_paragraph('Le code JavaScript s\'exécute dans le navigateur')
    
    doc.add_paragraph('Risque:', style='Heading 3')
    doc.add_paragraph('Vol de cookies/tokens de session, execution de code arbitraire')
    
    doc.add_paragraph('OWASP:', style='Heading 3')
    doc.add_paragraph('A07:2021 - Cross-Site Scripting')

    doc.add_heading('Vulnérabilité #3: Debug Mode Activé', level=2)
    doc.add_paragraph('Description:', style='Heading 3')
    doc.add_paragraph(
        'L\'application Flask s\'exécute avec debug=True, ce qui permet '
        'l\'accès à une console Python interactive.'
    )
    
    doc.add_paragraph('Risque:', style='Heading 3')
    doc.add_paragraph('Exécution de code Python arbitraire sur le serveur')
    
    doc.add_paragraph('OWASP:', style='Heading 3')
    doc.add_paragraph('A01:2021 - Broken Access Control')

    doc.add_page_break()

    # ========== SECTION 8 ==========
    doc.add_heading('8. Exécution des Scans de Sécurité', level=1)

    doc.add_heading('Scanner Trivy (Vulnérabilités Docker)', level=2)
    doc.add_paragraph('Trivy scanne l\'image Docker pour détecter les vulnérabilités.')
    doc.add_paragraph('')
    doc.add_paragraph('Command:')
    doc.add_paragraph(
        'docker run --rm -v /var/run/docker.sock:/var/run/docker.sock '
        'aquasecurity/trivy image vulnerable-app:latest'
    )
    doc.add_paragraph('')
    doc.add_paragraph('Résultat attendu:')
    doc.add_paragraph('CRITICAL: 1-2 vulnérabilités', style='List Bullet')
    doc.add_paragraph('HIGH: 3-5 vulnérabilités', style='List Bullet')
    doc.add_paragraph('Packages: Flask 2.3.0, requests 2.28.0', style='List Bullet')

    doc.add_heading('Scanner Safety (Dépendances Python)', level=2)
    doc.add_paragraph('Safety scanne les dépendances Python pour les versions vulnérables.')
    doc.add_paragraph('')
    doc.add_paragraph('Commandes:')
    doc.add_paragraph('pip install safety', style='List Number')
    doc.add_paragraph('cd app && safety check', style='List Number')
    doc.add_paragraph('')
    doc.add_paragraph('Résultat attendu:')
    doc.add_paragraph('Flask 2.3.0: Vulnerability found', style='List Bullet')
    doc.add_paragraph('requests 2.28.0: Vulnerability found', style='List Bullet')

    doc.add_heading('Scanner TruffleHog (Détection de Secrets)', level=2)
    doc.add_paragraph('TruffleHog cherche les clés API, tokens, et autres secrets.')
    doc.add_paragraph('')
    doc.add_paragraph('Command:')
    doc.add_paragraph('pip install truffleHog')
    doc.add_paragraph('truffleHog filesystem .')
    doc.add_paragraph('')
    doc.add_paragraph('Résultat attendu:**')
    doc.add_paragraph('Aucun secret trouvé (bon signe!)', style='List Bullet')

    doc.add_page_break()

    # ========== SECTION 9 ==========
    doc.add_heading('9. Exploitation et Démonstration', level=1)

    doc.add_heading('Test 1: Exploitation SQL Injection', level=2)
    
    doc.add_heading('Requête Normale', level=3)
    doc.add_paragraph('URL: http://localhost:5000/search?query=admin')
    doc.add_paragraph('Result: Affiche 1 utilisateur')

    doc.add_heading('Injection SQL Simple', level=3)
    doc.add_paragraph('URL: http://localhost:5000/search?query=admin\' OR \'1\'=\'1')
    doc.add_paragraph('Result: Affiche TOUS les utilisateurs + leurs passwords')
    doc.add_paragraph('')
    doc.add_paragraph('Pourquoi ça marche:')
    doc.add_paragraph('Query SQL devient: SELECT * FROM users WHERE username LIKE \'%admin\' OR \'1\'=\'1%\'')
    doc.add_paragraph('La condition \'1\'=\'1\' est TOUJOURS vraie')
    doc.add_paragraph('Donc retourne tous les enregistrements')

    doc.add_heading('Test 2: Exploitation XSS', level=2)
    
    doc.add_heading('Via Terminal', level=3)
    doc.add_paragraph('URL: http://localhost:5000/reflect?param=<script>alert(\'XSS\')</script>')
    
    doc.add_heading('Via Navigateur (Recommandé)', level=3)
    doc.add_paragraph('1. Ouvrir: http://localhost:5000/reflect?param=<h1>HACKED</h1>')
    doc.add_paragraph('2. Voir "HACKED" s\'afficher en gros')
    doc.add_paragraph('3. Inspecter le code HTML (F12)')
    doc.add_paragraph('4. Voir que les balises HTML ne sont pas échappées')

    doc.add_page_break()

    # ========== SECTION 10 ==========
    doc.add_heading('10. Comment Corriger les Failles', level=1)

    doc.add_heading('Fix #1: SQL Injection → Prepared Statements', level=2)
    doc.add_paragraph('Avant (VULNÉRABLE):')
    doc.add_paragraph(
        'sql_query = f"SELECT * FROM users WHERE username LIKE \'%{query}%\'"\n'
        'cursor.execute(sql_query)',
        style='List Bullet'
    )
    
    doc.add_paragraph('Après (SÉCURISÉ):')
    doc.add_paragraph(
        'sql_query = "SELECT * FROM users WHERE username LIKE ?"\n'
        'cursor.execute(sql_query, (f\'%{query}%\',))',
        style='List Bullet'
    )
    
    doc.add_paragraph('Bénéfice: Les paramètres ? sont automatiquement échappés par SQLite')

    doc.add_heading('Fix #2: XSS → Échappement HTML', level=2)
    doc.add_paragraph('Avant (VULNÉRABLE):')
    doc.add_paragraph(
        'html = f"<p>Votre paramètre: {param}</p>"',
        style='List Bullet'
    )
    
    doc.add_paragraph('Après (SÉCURISÉ):')
    doc.add_paragraph(
        'from flask import escape\n'
        'html = f"<p>Votre paramètre: {escape(param)}</p>"',
        style='List Bullet'
    )
    
    doc.add_paragraph('Bénéfice: escape() convertit < en &lt;, > en &gt;, etc.')

    doc.add_heading('Fix #3: Debug Mode → Désactiver', level=2)
    doc.add_paragraph('Avant (VULNÉRABLE):')
    doc.add_paragraph('app.run(debug=True)', style='List Bullet')
    
    doc.add_paragraph('Après (SÉCURISÉ):')
    doc.add_paragraph('app.run(debug=False)', style='List Bullet')

    doc.add_heading('Fix #4: Dépendances → Mettre à jour', level=2)
    doc.add_paragraph('Commandes:')
    doc.add_paragraph('pip install --upgrade flask requests', style='List Number')
    doc.add_paragraph('pip freeze > app/requirements.txt', style='List Number')

    doc.add_page_break()

    # ========== SECTION 11 ==========
    doc.add_heading('11. Évolution Future: Ajouter un SOC', level=1)

    doc.add_paragraph('Quand vous serez prêt(e), vous pouvez ajouter une infrastructure SOC '
                     '(Security Operations Center) avec ELK Stack (Elasticsearch, Logstash, Kibana).')

    doc.add_heading('Étape 1: Décommenter le SOC', level=2)
    doc.add_paragraph('Fichier: docker-compose.yml')
    doc.add_paragraph('Décommenter les services Elasticsearch, Logstash, Kibana')

    doc.add_heading('Étape 2: Créer Logstash Configuration', level=2)
    doc.add_paragraph('Fichier: logstash.conf')
    doc.add_paragraph('Destination: Racine du projet')

    doc.add_heading('Étape 3: Configurer les Logs', level=2)
    doc.add_paragraph('Envoyer les logs de l\'app vers Logstash')
    doc.add_paragraph('Logstash les traite et les envoie à Elasticsearch')

    doc.add_heading('Étape 4: Accéder à Kibana', level=2)
    doc.add_paragraph('URL: http://localhost:5601')
    doc.add_paragraph('Créer des index patterns et dashboards')

    doc.add_heading('Étape 5: Ajouter des Alertes', level=2)
    doc.add_paragraph('Installer Elastalert')
    doc.add_paragraph('Configurer les règles de détection')
    doc.add_paragraph('Intégrer Slack ou Email pour les notifications')

    doc.add_page_break()

    # ========== SECTION 12 ==========
    doc.add_heading('12. Checklists et Validation', level=1)

    doc.add_heading('Checklist Installation', level=2)
    checklist_install = [
        'Docker Desktop est installé et lancé',
        'Git est installé',
        'Vous êtes dans le dossier DevSecOps',
        'Les fichiers sont tous présents',
    ]
    for item in checklist_install:
        p = doc.add_paragraph(item, style='List Bullet')
        p.paragraph_format.left_indent = Inches(0.25)

    doc.add_heading('Checklist Build & Déploiement', level=2)
    checklist_deploy = [
        'Image Docker construite: docker build -t vulnerable-app:latest ./app',
        'Services lancés: docker-compose up -d',
        'Container actif: docker ps montre devsecops-vulnerable-app',
        'App répond: http://localhost:5000 fonctionne',
    ]
    for item in checklist_deploy:
        p = doc.add_paragraph(item, style='List Bullet')
        p.paragraph_format.left_indent = Inches(0.25)

    doc.add_heading('Checklist Vulnérabilités', level=2)
    checklist_vulns = [
        'SQL Injection: Query malveillante retourne tous les users',
        'SQL Injection: Voir les passwords en clair',
        'XSS: Code <script> s\'exécute',
        'XSS: Developer console montre le code injecté',
    ]
    for item in checklist_vulns:
        p = doc.add_paragraph(item, style='List Bullet')
        p.paragraph_format.left_indent = Inches(0.25)

    doc.add_heading('Checklist Scans', level=2)
    checklist_scans = [
        'Trivy détecte 5+ vulnérabilités',
        'Safety détecte 1+ problème',
        'TruffleHog trouve 0 secrets',
        'Résultats dans terminal visibles',
    ]
    for item in checklist_scans:
        p = doc.add_paragraph(item, style='List Bullet')
        p.paragraph_format.left_indent = Inches(0.25)

    doc.add_heading('Checklist Succès Final', level=2)
    checklist_final = [
        'Vous avez compris les 3 vulnérabilités',
        'Vous savez les exploiter',
        'Vous savez les scanner',
        'Vous savez les corriger',
        'docker-compose down nettoie complètement',
    ]
    for item in checklist_final:
        p = doc.add_paragraph(item, style='List Bullet')
        p.paragraph_format.left_indent = Inches(0.25)

    doc.add_page_break()

    # ========== CONCLUSION ==========
    doc.add_heading('Conclusion', level=1)

    doc.add_paragraph(
        'Ce projet DevSecOps offre une excellente introduction à la sécurité '
        'informatique et aux pratiques DevOps. En parcourant ce guide et '
        'en exécutant les exercices, vous aurez acquis une compréhension '
        'solide de:'
    )
    
    conclusions = [
        'Les vulnérabilités web courantes et comment les exploiter',
        'Les outils de scanning de sécurité modernes',
        'L\'intégration de la sécurité dans le pipeline de développement',
        'Les bonnes pratiques de développement sécurisé',
    ]
    for conclusion in conclusions:
        doc.add_paragraph(conclusion, style='List Bullet')

    doc.add_paragraph('')
    doc.add_paragraph('Prochaines étapes recommandées:')
    next_steps = [
        'Commencer par DEMARRAGE_RAPIDE.txt (5 minutes)',
        'Lire README.md pour une vue d\'ensemble (30 minutes)',
        'Suivre GUIDE_SIMPLE.txt phase par phase (2 heures)',
        'Fixer progressivement les vulnérabilités trouvées',
        'Pousser vers GitHub et voir le pipeline automatique',
        'Ajouter un SOC quand vous serez prêt(e)',
    ]
    for step in next_steps:
        doc.add_paragraph(step, style='List Number')

    doc.add_paragraph('')
    doc.add_paragraph(
        'Bonne chance dans votre apprentissage DevSecOps! 🚀',
        style='Heading 2'
    )

    # Sauvegarder le document
    output_file = 'Projet_DevSecOps_Complet.docx'
    doc.save(output_file)
    
    return output_file


if __name__ == '__main__':
    print('🔄 Génération du document Word...')
    print()
    
    result = create_devsecops_document()
    
    if result:
        print(f'✅ Document créé avec succès: {result}')
        print(f'📁 Emplacement: C:\\Users\\Messaoud\\Documents\\DevSecOps\\{result}')
        print()
        print('📖 Le document contient:')
        print('   • Vue d\'ensemble du projet')
        print('   • Technologies utilisées (tables)')
        print('   • Architecture générale')
        print('   • Structure des fichiers')
        print('   • Installation étape par étape')
        print('   • Démarrage du projet')
        print('   • Les 3 vulnérabilités principales')
        print('   • Exécution des scans')
        print('   • Exploitation et démonstration')
        print('   • Comment corriger les failles')
        print('   • Évolution future (SOC)')
        print('   • Checklists et validation')
        print()
        print('🎉 Ouvrez le fichier avec Microsoft Word ou LibreOffice!')
    else:
        print('❌ Impossible de générer le document')
        print('📝 Alternative: Voir les fichiers markdown dans le dossier DevSecOps/')
