# Simulation d'un handover Xn en 5G
Mini-projet realisé par Ilham Chiba, encadré par M. EL GHAZI (EST Fès), 2026-2027.
!!video de simulation est inséré dans la fin du document 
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

Pour réaliser cette simulation, j'ai suivi les étapes suivantes :

### 1. Lancement de la première antenne

```bash
./build/nr-gnb -c config/xn-handover-example/gnb1.yaml
```

**Résultat obtenu :**
- NG Setup ... successful.

### 2. Lancement du téléphone

```bash
sudo ip netns exec ue ./build/nr-ue -c config/xn-handover-example/ue.yaml
```

**Résultat obtenu :**
- PDU Session ... successful.

### 3. Lancement de la deuxième antenne

```bash
./build/nr-gnb -c config/xn-handover-example/gnb2.yaml
```

**Résultat obtenu :**
- NG Setup ... successful.

### 4. Lancement du Ping

```bash
sudo ip netns exec ue ping -i 0.2 -I uesimtun0 10.45.0.1
```

**Résultat obtenu :**
- Réception de réponses continues.

### 5. Exécution du script de mobilité

```bash
python3 mobility.py
```

**Résultats obtenus :**
- Deux Xn handovers triggered.
- Dans le journal du téléphone, on observe :
  - Serving cell 1 → 2.
  - Puis serving cell 2 → 1.
- Dans les journaux des deux antennes, on observe :
  - TARGET.
  - COMPLETE.
- Après l'arrêt du ping, on consulte les statistiques des paquets.
- Après la coupure de l'antenne 1, on observe le basculement du téléphone vers l'antenne 2.
- 
### Vidéo de démonstration
j'ai essayé de faire le max possible pour la calitè du vidéo, mais il reste de weak quality c'est pour cela j'ai ajouté les screenshots dans le rapport et aussi dans cet repository pour mieux voir les étapes.

[voir la vidéo de démonstration](https://drive.google.com/file/d/1J-aRKEyE3cmwjhgn3saxuVfO4EUZDVYe/view?usp=drivesdk)
