#!/bin/python3
import subprocess
import random

def time_command(command):
    """
    Fonction pour mesurer le temps d'exécution et la consommation mémoire
    :param command: commande à exécuter
    """
    result = subprocess.run("/usr/bin/time -f'%U %M' "+command, shell=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    res = result.stderr.decode("utf-8")
    return res.split("\n")[0].split(" ")
    
# Main 
def main():
    print(",".join(["xp","n","m","algo","time","memory"]))
    for m in [2,10000,10000000]:
        for n in [100000]:
            for xp in range(20):
                n = random.randint(100, 100000)
                for algo in ["Naive", "Rapide", "Generation"]:
                    output = time_command("python3 recherche.py {0} {1} {2}".format(algo, n, m))
                    print(",".join([str(s) for s in [xp,n,m,algo]+output]), flush=True)

if __name__ == "__main__":
    main()
