import math, re, subprocess, time

CLI = "./build/nr-cli"
G = {1: ("UERANSIM-gnb-999-70-1", "127.0.0.1", 0),
     2: ("UERANSIM-gnb-999-70-2", "127.0.0.2", 1000)}

def cli(nom, cmd):
    return subprocess.check_output([CLI, nom, "-e", cmd], text=True)

def signal(x, pos):   # modèle simplifié, en dBm
    return -60 - 30 * math.log10(max(abs(x - pos), 10) / 10)

actuelle = 1
for x in list(range(0, 1001, 50)) + list(range(950, -1, -50)):
    autre = 3 - actuelle
    s, v = signal(x, G[actuelle][2]), signal(x, G[autre][2])
    print(f"x={x} m  gNB{actuelle}={s:.1f}  gNB{autre}={v:.1f}")
    if v > s + 3:     # marge de 3 dB contre les allers-retours
        ue = re.search(r"ue-id:\s*(\d+)", cli(G[actuelle][0], "ue-list")).group(1)
        print(cli(G[actuelle][0], f"xn-handover {ue} {G[autre][1]}"))
        actuelle = autre
    time.sleep(1)
