#!/usr/bin/env python3

import paramiko
import time
from datetime import datetime
import os

def create_log_file():
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    log_filename = f"iptables_automation_{timestamp}.log"
    
    try:
        with open(log_filename, 'w', encoding='utf-8') as f:
            f.write(f"=== LOG D'AUTOMATISATION IPTABLES - {datetime.now()} ===\n")
            f.write("Projet ESIEE 2025-2026 - Programmation Réseaux\n")
            f.write("VERSION 3 : Script complet avec fichier log\n")
            f.write("=" * 70 + "\n\n")
        
        print(f"Fichier de log créé: {log_filename}")
        return log_filename
        
    except Exception as e:
        print(f"ERREUR création fichier log: {e}")
        return None

def write_to_log(log_filename, message):
    if log_filename:
        try:
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            with open(log_filename, 'a', encoding='utf-8') as f:
                f.write(f"[{timestamp}] {message}\n")
        except Exception as e:
            print(f"Erreur écriture log: {e}")

def load_rules_from_file(filename, log_filename):
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            lines = f.readlines()
        
        rules = []
        for line_num, line in enumerate(lines, 1):
            line = line.strip()
            if line and line.startswith('iptables'):
                rules.append((line_num, line))
        
        message = f"Fichier {filename} lu avec succès - {len(rules)} règles trouvées"
        print(message)
        write_to_log(log_filename, message)
        
        write_to_log(log_filename, "RÈGLES À APPLIQUER:")
        for line_num, rule in rules:
            write_to_log(log_filename, f"  Ligne {line_num}: {rule}")
        write_to_log(log_filename, "")
        
        return rules
        
    except FileNotFoundError:
        error_msg = f"ERREUR: Fichier {filename} non trouvé"
        print(error_msg)
        write_to_log(log_filename, error_msg)
        return []
    except Exception as e:
        error_msg = f"ERREUR lors de la lecture: {e}"
        print(error_msg)
        write_to_log(log_filename, error_msg)
        return []

def establish_ssh_connection(host, port, username, password, log_filename):
    try:
        message = f"Tentative de connexion SSH vers {host}:{port} (utilisateur: {username})"
        print(message)
        write_to_log(log_filename, message)
        
        ssh = paramiko.SSHClient()
        ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
        ssh.connect(host, port, username, password, timeout=30)
        
        success_msg = "Connexion SSH établie avec succès"
        print(success_msg)
        write_to_log(log_filename, success_msg)
        return ssh
        
    except paramiko.AuthenticationException:
        error_msg = "ERREUR: Échec de l'authentification SSH"
        print(error_msg)
        write_to_log(log_filename, error_msg)
        return None
    except paramiko.SSHException as e:
        error_msg = f"ERREUR SSH: {e}"
        print(error_msg)
        write_to_log(log_filename, error_msg)
        return None
    except Exception as e:
        error_msg = f"ERREUR de connexion: {e}"
        print(error_msg)
        write_to_log(log_filename, error_msg)
        return None

def execute_remote_iptables_rule(ssh, rule_info, log_filename):
    try:
        line_num, rule = rule_info
        
        send_msg = f"ENVOI règle ligne {line_num}: {rule}"
        print(send_msg)
        write_to_log(log_filename, send_msg)
        
        write_to_log(log_filename, f"RÈGLE COPIÉE: {rule}")
        
        stdin, stdout, stderr = ssh.exec_command(rule)
        
        time.sleep(2)
        
        return_code = stdout.channel.recv_exit_status()
        
        output_lines = stdout.readlines()
        error_lines = stderr.readlines()
        
        print(f"Type d'output: {type(output_lines)}")
        write_to_log(log_filename, f"Type d'output: {type(output_lines)}")
        print(f"Output lines: {output_lines}")
        write_to_log(log_filename, f"Output lines: {output_lines}")
        
        output = ''.join(output_lines).strip()
        error = ''.join(error_lines).strip()
        
        code_msg = f"Code de retour récupéré: {return_code}"
        print(code_msg)
        write_to_log(log_filename, code_msg)
        
        if return_code == 0:
            status_msg = "Statut: Succès - Règle appliquée"
            result_status = "SUCCÈS"
        elif return_code == 1:
            status_msg = "Statut: Erreur générale"
            result_status = "ÉCHEC"
        elif return_code == 2:
            status_msg = "Statut: Usage incorrect de la commande"
            result_status = "ÉCHEC"
        elif return_code == 3:
            status_msg = "Statut: Problème avec les modules kernel"
            result_status = "ÉCHEC"
        elif return_code == 4:
            status_msg = "Statut: Règle déjà présente ou problème de table"
            result_status = "SUCCÈS"
        elif return_code == 5:
            status_msg = "Statut: Chaîne inexistante"
            result_status = "ÉCHEC"
        elif return_code == 6:
            status_msg = "Statut: Cible incorrecte"
            result_status = "ÉCHEC"
        else:
            status_msg = f"Statut: Code de retour inconnu ({return_code})"
            result_status = "ÉCHEC"
        
        print(status_msg)
        write_to_log(log_filename, status_msg)
        
        if error:
            error_msg = f"Erreur standard: {error}"
            print(error_msg)
            write_to_log(log_filename, error_msg)
        
        result_msg = f"RÉSULTAT: {result_status}"
        print(result_msg)
        write_to_log(log_filename, result_msg)
        write_to_log(log_filename, "-" * 50)
        
        return return_code in [0, 4]
        
    except Exception as e:
        error_msg = f"ERREUR lors de l'exécution: {e}"
        print(error_msg)
        write_to_log(log_filename, error_msg)
        return False

def verify_rules_applied(ssh, log_filename):
    try:
        verify_msg = "=== VÉRIFICATION - RÈGLES APPLIQUÉES ==="
        print(verify_msg)
        write_to_log(log_filename, verify_msg)
        
        stdin, stdout, stderr = ssh.exec_command("iptables -L INPUT -n")
        time.sleep(2)
        
        output_lines = stdout.readlines()
        print(f"Type d'output INPUT: {type(output_lines)}")
        print(f"Règles INPUT: {output_lines}")
        
        input_msg = "Règles INPUT actuelles sur le serveur:"
        write_to_log(log_filename, input_msg)
        write_to_log(log_filename, f"Type: {type(output_lines)}")
        write_to_log(log_filename, f"Contenu: {output_lines}")
        
        stdin, stdout, stderr = ssh.exec_command("iptables -L OUTPUT -n")
        time.sleep(2)
        
        output_lines = stdout.readlines()
        print(f"Type d'output OUTPUT: {type(output_lines)}")
        print(f"Règles OUTPUT: {output_lines}")
        
        output_msg = "Règles OUTPUT actuelles sur le serveur:"
        write_to_log(log_filename, output_msg)
        write_to_log(log_filename, f"Type: {type(output_lines)}")
        write_to_log(log_filename, f"Contenu: {output_lines}")
        
    except Exception as e:
        error_msg = f"Erreur lors de la vérification: {e}"
        print(error_msg)
        write_to_log(log_filename, error_msg)

def main():
    print("=" * 70)
    print("VERSION 3 - AUTOMATISATION IPTABLES VIA SSH")
    print("Client: Windows | Serveur: Kali Linux")
    print("Projet ESIEE 2025-2026 - Programmation Réseaux")
    print("(VERSION COMPLÈTE avec fichier log)")
    print("=" * 70)
    
    log_filename = create_log_file()
    if not log_filename:
        print("Impossible de créer le fichier de log - Arrêt")
        return
    
    write_to_log(log_filename, "=== DÉBUT DE L'AUTOMATISATION IPTABLES ===")
    
    rules = load_rules_from_file("rules.txt", log_filename)
    if not rules:
        write_to_log(log_filename, "Aucune règle trouvée - Arrêt du programme")
        print("Aucune règle trouvée - Arrêt du programme")
        return
    
    print("\nConfiguration de la connexion SSH:")
    host = input("Adresse IP du serveur [192.168.174.128]: ") or "192.168.174.128"
    port = int(input("Port SSH [22]: ") or "22")
    username = input("Nom d'utilisateur [root]: ") or "root"
    password = input("Mot de passe: ")
    
    write_to_log(log_filename, f"Paramètres connexion: {host}:{port} - utilisateur: {username}")
    
    ssh = establish_ssh_connection(host, port, username, password, log_filename)
    if not ssh:
        write_to_log(log_filename, "Impossible d'établir la connexion SSH - Arrêt")
        print("Impossible d'établir la connexion SSH - Arrêt")
        return
    
    try:
        start_msg = f"Début du traitement de {len(rules)} règles iptables"
        print(start_msg)
        write_to_log(log_filename, start_msg)
        print("=" * 70)
        
        success_count = 0
        failed_count = 0
        
        for i, rule in enumerate(rules, 1):
            rule_header = f"--- RÈGLE {i}/{len(rules)} ---"
            print(rule_header)
            write_to_log(log_filename, rule_header)
            
            if execute_remote_iptables_rule(ssh, rule, log_filename):
                success_count += 1
            else:
                failed_count += 1
            
            print("-" * 50)
        
        verify_rules_applied(ssh, log_filename)
        
        summary_header = "RÉSUMÉ FINAL - VERSION 3"
        print("\n" + "=" * 70)
        print(summary_header)
        print("=" * 70)
        write_to_log(log_filename, "=" * 70)
        write_to_log(log_filename, summary_header)
        write_to_log(log_filename, "=" * 70)
        
        summary_lines = [
            f"Total des règles traitées: {len(rules)}",
            f"Règles appliquées avec succès: {success_count}",
            f"Règles en échec: {failed_count}"
        ]
        
        for line in summary_lines:
            print(line)
            write_to_log(log_filename, line)
        
        if failed_count == 0:
            final_msg = "RÉSULTAT: Toutes les règles ont été appliquées avec succès!"
            success_msg = "VERSION 3 terminée avec succès"
        else:
            final_msg = f"ATTENTION: {failed_count} règle(s) ont échoué"
            success_msg = "VERSION 3 terminée avec des erreurs"
        
        print(f"\n{final_msg}")
        print(success_msg)
        write_to_log(log_filename, final_msg)
        write_to_log(log_filename, success_msg)
        
        print("=" * 70)
        write_to_log(log_filename, "=" * 70)
        write_to_log(log_filename, "=== FIN DE L'AUTOMATISATION IPTABLES ===")
        
        print(f"\nFichier de log sauvegardé: {log_filename}")
            
    finally:
        ssh.close()
        close_msg = "Connexion SSH fermée"
        print(close_msg)
        write_to_log(log_filename, close_msg)

if __name__ == "__main__":
    main()