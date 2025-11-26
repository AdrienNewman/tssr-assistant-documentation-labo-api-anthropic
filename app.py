from flask import Flask, render_template, request, jsonify, send_file
import os
import json
from datetime import datetime
from pathlib import Path
import anthropic

app = Flask(__name__)

# Configuration
DATA_DIR = Path("/opt/doc-lab/data")
DOCS_DIR = Path("/opt/doc-lab/docs")
DATA_DIR.mkdir(exist_ok=True)
DOCS_DIR.mkdir(exist_ok=True)

JOURNAL_FILE = DATA_DIR / "journal.json"

# Initialiser le fichier journal s'il n'existe pas
if not JOURNAL_FILE.exists():
    with open(JOURNAL_FILE, 'w') as f:
        json.dump([], f)

def load_journal():
    """Charge les entrées du journal"""
    with open(JOURNAL_FILE, 'r') as f:
        return json.load(f)

def save_journal(entries):
    """Sauvegarde les entrées du journal"""
    with open(JOURNAL_FILE, 'w') as f:
        json.dump(entries, f, indent=2)

def call_ai_api(prompt, context=""):
    """Appelle l'API Claude pour générer de la documentation"""
    api_key = os.getenv('ANTHROPIC_API_KEY')
    
    if not api_key:
        return {"error": "Clé API non configurée. Ajoutez ANTHROPIC_API_KEY dans /opt/doc-lab/.env"}
    
    try:
        client = anthropic.Anthropic(api_key=api_key)
        
        full_prompt = f"""Tu es un assistant spécialisé dans la rédaction de documentation technique pour un dossier professionnel TSSR (Technicien Supérieur Systèmes et Réseaux).

Contexte du laboratoire :
- Serveur Proxmox (192.168.1.100)
- Domaine Active Directory : protolab.local
- Windows Server 2022 (192.168.1.10)

{context}

Tâche : À partir des notes suivantes, génère une documentation professionnelle structurée en Markdown avec :
1. Titre et contexte
2. Objectifs techniques
3. Étapes de réalisation détaillées
4. Problèmes rencontrés et solutions (si mentionnés)
5. Compétences TSSR mobilisées
6. Captures/commandes importantes

Notes de l'utilisateur :
{prompt}

Génère une documentation claire, professionnelle et complète."""

        message = client.messages.create(
            model="claude-sonnet-4-20250514",
            max_tokens=2000,
            messages=[
                {"role": "user", "content": full_prompt}
            ]
        )
        
        return {"content": message.content[0].text}
    
    except Exception as e:
        return {"error": f"Erreur API : {str(e)}"}

@app.route('/')
def index():
    """Page d'accueil - Saisie du journal"""
    return render_template('index.html')

@app.route('/api/entries', methods=['GET'])
def get_entries():
    """Récupère toutes les entrées du journal"""
    entries = load_journal()
    return jsonify(entries)

@app.route('/api/entry', methods=['POST'])
def add_entry():
    """Ajoute une nouvelle entrée au journal"""
    data = request.json
    
    entries = load_journal()
    
    new_entry = {
        'id': len(entries) + 1,
        'date': datetime.now().isoformat(),
        'title': data.get('title', 'Sans titre'),
        'content': data.get('content', ''),
        'tags': data.get('tags', [])
    }
    
    entries.append(new_entry)
    save_journal(entries)
    
    return jsonify({'success': True, 'entry': new_entry})

@app.route('/api/generate', methods=['POST'])
def generate_documentation():
    """Génère la documentation à partir des entrées sélectionnées"""
    data = request.json
    entry_ids = data.get('entry_ids', [])
    
    entries = load_journal()
    selected_entries = [e for e in entries if e['id'] in entry_ids]
    
    if not selected_entries:
        return jsonify({'error': 'Aucune entrée sélectionnée'}), 400
    
    # Préparer le contexte pour l'IA
    context = "Entrées du journal à documenter :\n\n"
    for entry in selected_entries:
        context += f"Date : {entry['date']}\n"
        context += f"Titre : {entry['title']}\n"
        context += f"Contenu :\n{entry['content']}\n\n"
        context += "---\n\n"
    
    # Appeler l'IA
    result = call_ai_api(context)
    
    if 'error' in result:
        return jsonify(result), 500
    
    # Sauvegarder la documentation générée
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    doc_filename = f"documentation_{timestamp}.md"
    doc_path = DOCS_DIR / doc_filename
    
    with open(doc_path, 'w') as f:
        f.write(result['content'])
    
    return jsonify({
        'success': True,
        'content': result['content'],
        'filename': doc_filename
    })

@app.route('/api/docs', methods=['GET'])
def list_docs():
    """Liste toutes les documentations générées"""
    docs = []
    for doc_file in sorted(DOCS_DIR.glob("*.md"), reverse=True):
        docs.append({
            'filename': doc_file.name,
            'date': datetime.fromtimestamp(doc_file.stat().st_mtime).isoformat()
        })
    return jsonify(docs)

@app.route('/api/docs/<filename>', methods=['GET'])
def get_doc(filename):
    """Récupère une documentation spécifique"""
    doc_path = DOCS_DIR / filename
    if doc_path.exists():
        return send_file(doc_path, as_attachment=True)
    return jsonify({'error': 'Document non trouvé'}), 404

@app.route('/docs')
def docs_page():
    """Page d'affichage des documentations"""
    return render_template('docs.html')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
