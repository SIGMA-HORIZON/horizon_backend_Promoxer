# FastAPI Proxmox Manager

Une API REST complète développée en Python (via FastAPI) permettant de gérer les machines virtuelles sur un serveur [Proxmox VE](https://proxmox.com/). Ce projet interagit avec l'API de Proxmox en utilisant la bibliothèque python `proxmoxer`.

## 🚀 Fonctionnalités

* **Création de VM** : Instancie une VM de zéro (avec allocation RAM/CPU) ou en clonant un template existant.
* **Gestion du cycle de vie** : Démarrer, arrêter ou suspendre (mettre en pause) une VM existante.
* **Informations** : Récupérer la liste complète des VMs ainsi que le statut en temps réel d'une VM spécifique (métadonnées, PID, usage mémoire/cpu, etc.).

## 📋 Prérequis

* Python 3.8+
* Un accès à un serveur Proxmox VE
* Un **Token d'API Proxmox** (Généré depuis l'interface web Proxmox : *Datacenter -> Permissions -> API Tokens*. Assurez-vous d'enlever 'Privilege Separation' ou de donner les bons rôles)

## 🛠️ Installation

1. **Se placer dans le dossier du projet**

2. **Créer un environnement virtuel python** :
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Installer les dépendances** :
   ```bash
   pip install -r requirements.txt
   ```

4. **Configuration de l'environnement** :
   Le projet utilise des variables d'environnement pour l'authentification.
   Copiez le fichier d'exemple vers `.env` et adaptez les valeurs avec vos identifiants réels :
   ```bash
   cp .env.example .env
   ```

## 💻 Démarrage du serveur

Lancez le serveur via `uvicorn`. La commande ci-dessous écoute sur le port 8000 et ouvre l'accès hors de l'adresse loopback, permettant d'interroger l'API depuis une autre machine (votre navigateur local, Postman etc.) :

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

Une fois démarré, vous pouvez accéder à la **documentation interactive Swagger XML** (qui inclut tous les schemas d'entrée) générée automatiquement par FastAPI sur :
👉 `http://IP_DE_VOTRE_MACHINE:8000/docs`

## 📡 Exemples d'utilisation (Endpoints)

* **`GET /vm`** : Liste toutes les VMs de votre nœud.
* **`POST /vm/create`** (Créer de zéro ou avec template) :
  Exemple JSON Body (Vierge, sans template):
  ```json
  {
    "vmid": 105,
    "name": "nouvelleVM",
    "memory": 4096,
    "cores": 4,
    "net0": "virtio,bridge=vmbr0"
  }
  ```
  Exemple JSON Body (Avec clone d'un template id: 9000):
  ```json
  {
    "vmid": 106,
    "name": "VM_Cloned",
    "template_vmid": 9000,
    "memory": 2048,
    "cores": 2
  }
  ```
* **`POST /vm/{vmid}/start`** : Démarre la machine.
* **`POST /vm/{vmid}/stop`** : Arrête la machine.
* **`POST /vm/{vmid}/pause`** : Met la VM en pause.
* **`GET /vm/{vmid}/status`** : Récupère le statut détaillé.

## 🛡️ Problèmes liés aux Certificats (SSL)
Si votre serveur Proxmox utilise des certificats SSL auto-signés d'origine (très fréquent), l'application est configurée pour autoriser la connexion de manière non sécurisée si vous passez le paramètre `PROXMOX_VERIFY_SSL=False` dans le `.env`.
