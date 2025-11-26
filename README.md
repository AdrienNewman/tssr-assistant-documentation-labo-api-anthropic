
# 📝 Assistant de Documentation TSSR

Assistant intelligent de documentation pour laboratoire d'infrastructure IT, créé dans le cadre de la préparation du titre TSSR (Technicien Supérieur Systèmes et Réseaux).

## 🎯 Objectif

Automatiser la création de documentation professionnelle pour un dossier professionnel TSSR en utilisant l'intelligence artificielle pour transformer des notes quotidiennes en documentation technique structurée.

## ✨ Fonctionnalités

- 📔 **Journal de bord** : Interface web pour saisir rapidement les actions réalisées
- 🤖 **Génération IA** : Transformation automatique des notes en documentation professionnelle via l'API Claude (Anthropic)
- 📚 **Gestion documentaire** : Historique et téléchargement des documentations générées
- 🐳 **Conteneurisation** : Déployé dans un conteneur LXC Proxmox (léger et performant)
- 🔄 **Service systemd** : Démarrage automatique et gestion robuste

## 🏗️ Architecture
```
Proxmox VE
└── Conteneur LXC (Ubuntu 22.04)
    ├── Flask (serveur web)
    ├── Python 3 (backend)
    └── API Claude (génération IA)
```

**Ressources utilisées** :
- CPU : 1 cœur
- RAM : 512 MB
- Disque : 8 GB

## 🚀 Installation

### Prérequis

- Serveur Proxmox VE
- Clé API Anthropic (Claude)
- Connexion internet

### Étapes

1. **Créer un conteneur LXC Ubuntu 22.04**
```bash
   # Dans Proxmox : Create CT
   # Hostname: doc-lab
   # Resources: 1 CPU, 512MB RAM, 8GB disk
```

2. **Cloner le dépôt**
```bash
   cd /opt
   git clone https://github.com/votre-username/tssr-doc-lab-assistant.git doc-lab
   cd doc-lab
```

3. **Installer les dépendances**
```bash
   apt update && apt install python3 python3-pip python3-venv -y
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
```

4. **Configurer l'API**
```bash
   cp .env.example .env
   nano .env
   # Ajoutez votre clé API Anthropic
```

5. **Créer le service systemd**
```bash
   cp doc-lab.service /etc/systemd/system/
   systemctl daemon-reload
   systemctl enable doc-lab
   systemctl start doc-lab
```

6. **Accéder à l'application**
```
   http://[IP-du-conteneur]:5000
```

## 📖 Utilisation

1. **Saisir une action** dans le journal de bord
2. **Décrire les étapes** réalisées, problèmes rencontrés, solutions
3. **Sélectionner** les entrées à documenter
4. **Générer** la documentation professionnelle
5. **Télécharger** le fichier Markdown généré

## 🛠️ Technologies

- **Backend** : Python 3, Flask
- **Frontend** : HTML5, CSS3, JavaScript
- **IA** : API Claude (Anthropic)
- **Infrastructure** : Proxmox VE, LXC
- **Gestion de service** : systemd

## 📁 Structure du projet
```
/opt/doc-lab/
├── app.py                 # Application Flask principale
├── templates/
│   ├── index.html        # Interface journal
│   └── docs.html         # Liste des documentations
├── static/               # Fichiers statiques (CSS, JS)
├── data/                 # Base de données (journal.json)
├── docs/                 # Documentations générées
├── venv/                 # Environnement virtuel Python
├── .env                  # Configuration (clés API)
├── requirements.txt      # Dépendances Python
└── README.md            # Ce fichier
```

## 🔒 Sécurité

⚠️ **Important** :
- Le fichier `.env` contient des clés API sensibles et n'est **pas** versionné
- Les données utilisateur (`data/` et `docs/`) ne sont **pas** synchronisées sur GitHub
- Utilisez des tokens API avec permissions limitées

## 📊 Compétences TSSR mobilisées

- ✅ Conteneurisation avec LXC
- ✅ Administration système Linux
- ✅ Développement web (Full Stack)
- ✅ Intégration d'API externes
- ✅ Gestion de services systemd
- ✅ Versioning avec Git/GitHub
- ✅ Documentation technique

## 📝 Licence

Ce projet est créé dans un cadre éducatif pour la préparation du titre TSSR.

## 👤 Auteur

Créé dans le cadre de la préparation du titre TSSR - Adrien Mercadier

## 🤝 Contribution

Les suggestions et améliorations sont les bienvenues ! N'hésitez pas à ouvrir une issue ou une pull request.

---

**Note** : Ce projet fait partie d'un laboratoire d'apprentissage complet incluant Active Directory, pfSense, et divers services conteneurisés.
