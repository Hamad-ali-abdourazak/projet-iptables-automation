# Projet: Automatisation iptables via SSH

## Description
Ce projet implémente l'automatisation du paramétrage des iptables sur un serveur Linux distant depuis un client Python utilisant SSH.

**Projet ESIEE 2025-2026 - Cours Programmation Réseaux**

## Architecture
```
Machine Client (Python)          Machine Serveur (Linux)
├── Script Python               ├── Serveur SSH
├── Fichier de règles           ├── iptables
└── Fichier de logs             └── Exécution des règles
         │                               │
         └─────── SSH/Paramiko ──────────┘
```

## Fonctionnalités
- ✅ Connexion SSH sécurisée avec Paramiko
- ✅ Lecture automatique du fichier de règles iptables
- ✅ Exécution séquentielle des règles sur le serveur distant
- ✅ Gestion des codes de retour iptables
- ✅ Logging complet avec timestamps
- ✅ Gestion d'erreurs robuste
- ✅ Interface utilisateur interactive

## Prérequis

### Environnement Python
- Python 3.6+
- Bibliothèque Paramiko

### Serveur Linux
- Serveur SSH actif
- Utilisateur avec privilèges sudo/root pour iptables
- iptables installé

## Installation

1. **Cloner/télécharger le projet**
```bash
cd /chemin/vers/projet
```

2. **Installer les dépendances**
```bash
pip install -r requirements.txt
```

## Configuration

### 1. Fichier de règles (`rules.txt`)
Le fichier contient une règle iptables par ligne. Les lignes vides et commentaires (débutant par #) sont ignorées.

**Exemple de règles incluses:**
- SSH (port 22) - INPUT/OUTPUT
- HTTP (port 80) - INPUT/OUTPUT  
- HTTPS (port 443) - INPUT/OUTPUT
- DNS (port 53) - INPUT/OUTPUT TCP/UDP
- FTP (port 21) - INPUT/OUTPUT

### 2. Configuration SSH
Le script demande interactivement:
- Adresse IP du serveur
- Port SSH (défaut: 22)
- Nom d'utilisateur
- Mot de passe

## Utilisation

### Exécution du script
```bash
python iptables_client.py
```

### Exemple d'exécution
```
=== AUTOMATISATION IPTABLES VIA SSH ===
Projet ESIEE 2025-2026 - Programmation Réseaux

Configuration de la connexion SSH:
Adresse IP du serveur: 192.168.1.100
Port SSH (défaut: 22): 22
Nom d'utilisateur: admin
Mot de passe: ********

[2025-09-30 14:30:15] === DÉBUT DE L'AUTOMATISATION IPTABLES ===
[2025-09-30 14:30:15] Fichier de règles lu: 12 règles trouvées
[2025-09-30 14:30:15] Tentative de connexion SSH vers 192.168.1.100:22
[2025-09-30 14:30:16] Connexion SSH établie avec succès
[2025-09-30 14:30:16] --- RÈGLE 1 ---
[2025-09-30 14:30:16] Commande: iptables -A INPUT -p tcp --dport 22 -j ACCEPT
[2025-09-30 14:30:17] Code de retour: 0 - Succès - Commande exécutée avec succès
[2025-09-30 14:30:17] ✓ SUCCÈS
...
```

## Structure des fichiers

```
projet-iptables-automation/
├── iptables_client.py      # Script principal
├── rules.txt               # Fichier de règles iptables
├── requirements.txt        # Dépendances Python
├── config_example.py       # Configuration exemple
├── README.md              # Cette documentation
└── iptables_execution.log # Fichier de logs (généré)
```

## Fichier de logs

Le fichier `iptables_execution.log` contient:
- Timestamp de chaque opération
- Commandes iptables exécutées
- Codes de retour et interprétation
- Sorties standard et d'erreur
- Résumé d'exécution

## Codes de retour iptables

| Code | Signification |
|------|---------------|
| 0    | Succès - Commande exécutée avec succès |
| 1    | Erreur générale - Problème dans la commande |
| 2    | Erreur de syntaxe - Paramètres incorrects |
| 3    | Erreur de version - Version iptables incompatible |
| 4    | Erreur de chargement - Impossible de charger le module |
| 5    | Erreur de sauvegarde - Impossible de sauvegarder |
| 6    | Erreur de restauration - Impossible de restaurer |

## Versions du projet

### VERSION 1 ✅
- Exécution des iptables en local sur le serveur Linux

### VERSION 2 ✅  
- Tout le sujet sauf la mise en œuvre du fichier log

### VERSION 3 ✅
- Implémentation complète avec fichier de logs

## Sécurité

⚠️ **Attention:** Ce script nécessite des privilèges élevés sur le serveur pour modifier les règles iptables.

**Recommandations:**
- Utiliser un utilisateur dédié avec privilèges limités
- Tester d'abord en mode lecture seule
- Sauvegarder la configuration iptables avant modification
- Utiliser des clés SSH plutôt que des mots de passe

## Dépannage

### Erreur de connexion SSH
- Vérifier l'adresse IP et le port
- Confirmer que le service SSH est actif sur le serveur
- Vérifier les identifiants de connexion

### Erreur d'exécution iptables
- Vérifier les privilèges utilisateur (sudo/root)
- Contrôler la syntaxe des règles dans `rules.txt`
- Vérifier que iptables est installé sur le serveur

### Erreur de fichier
- Confirmer que `rules.txt` existe et est lisible
- Vérifier les permissions d'écriture pour le fichier de log

## Auteur
Projet développé dans le cadre du cours "Programmation Réseaux" - ESIEE 2025-2026

## Date limite
**Vendredi 3 Octobre 2025 - 10h59**