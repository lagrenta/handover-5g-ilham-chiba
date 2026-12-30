# Simulation d'un handover Xn en 5G
Mini-projet realisé par Ilham Chiba, encadré par M. EL GHAZI (EST Fès), 2026-2027.

## Outils
Open5GS 2.8.0, [UERANSIM_XN](https://github.com/amir-ndr/UERANSIM_XN), Ubuntu sur VMware, Wireshark(juste pour montrer les échanges)

## Contenu
- `mobilite.py` : déplacement simulé et déclenchement du handover, c'est un script déja prêt pour la simulation , donc ce n'est pas de vrai mesures radio.
- `config/` : contient les fichiers de configuration des 2 antennes et du telphone avec clés masquées pour la pratique du sécurité
- `preuves/` : journaux, ping et Wireshark
## Résultats
| Handover | Durée totale |
|---|---|
| gNodeB-1 vers gNodeB-2 | 16,73 ms |
| gNodeB-2 vers gNodeB-1 | 7,08 ms |

Ping : 269 paquets envoyés, 269 reçus (0 perdu).
## Étapes de la simulation
pour faire cette simulation , j'ai suit les étapes suivantes :
1.lancer l'antenne 1 : ./build/nr-gnb -c config/xn-handover-example/gnb1.yaml
  résultats obtenus: NG Setup ... successful
2.lancer le telephone : sudo ip netns exec ue ./build/nr-ue -c config/xn-handover-example/ue1.yaml
  résultats obtenus: PDU Session ... successful
3.lancer le 2eme antenne : ./build/nr-gnb -c config/xn-handover-example/gnb2.yaml
  résultats obtenus: NG Setup ... successful
4.lancer le ping : sudo ip netns exec ue ping -i 0.2 -I uesimtun0 10.45.0.1
  résultats obtenus: des réponses continues
5.lancer le scripte : python3 mobilite.py 
  résultats obtenus: deux Xn handover triggered
on voit le journal du telephone : serving cell 1 -> 2, puis 2 -> 1 (basculement)
aprés en voit les journal des antennes 1 et 2 : -TARGET: COMPLETE-
aprés on arête le ping pour voir les statistiques des packets 
et aprés coupure de l'antenne 1 on voit le basculement du telephone vers l'antnne 2
