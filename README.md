# Simulation d'un handover Xn en 5G

Mini-projet d'Ilham Chiba, encadré par M. EL GHAZI (EST Fès), 2026-2027.

## Outils
Open5GS 2.8.0, [UERANSIM_XN](https://github.com/amir-ndr/UERANSIM_XN), Wireshark, Ubuntu sur VMware.

## Contenu
- `mobilite.py` : déplacement simulé et déclenchement du handover
- `config/` : les deux antennes et le téléphone (clés masquées)
- `preuves/` : journaux, ping et Wireshark

## Résultats
| Handover | Durée totale |
|---|---|
| gNodeB-1 vers gNodeB-2 | 16,73 ms |
| gNodeB-2 vers gNodeB-1 | 7,08 ms |

Ping : 269 paquets envoyés, 268 reçus (1 perdu).

## Captures d'écran

### [gNodeB-1 se connecte à l'AMF](preuves/1_gnb1_connexion.png)
![gNodeB-1 se connecte à l'AMF](preuves/1_gnb1_connexion.png)

### [Journal du téléphone : deux handovers](preuves/2_journal_telephone.png)
![Journal du téléphone : deux handovers](preuves/2_journal_telephone.png)

### [Sortie du script de mobilité](preuves/3_script_mobilite.png)
![Sortie du script de mobilité](preuves/3_script_mobilite.png)

### [Handover aller](preuves/4_handover_aller.png)
![Handover aller](preuves/4_handover_aller.png)

### [Handover retour](preuves/5_handover_retour.png)
![Handover retour](preuves/5_handover_retour.png)

### [Statistiques du ping](preuves/6_ping.png)
![Statistiques du ping](preuves/6_ping.png)

### [Messages Wireshark](preuves/7_wireshark.png)
![Messages Wireshark](preuves/7_wireshark.png)

## Limites
Radio simulée, déclenchement par script, Xn simplifié, test sur une seule machine.
