from datetime import datetime
import sys
import time


noel = datetime(2026, 12, 25)

try:
    while True:
        restant = int((noel - datetime.now()).total_seconds())

        if restant <= 0:
            print()
            print("Joyeux Noël ! 🎄")
            break

        jours, restant = divmod(restant, 86400)
        heures, restant = divmod(restant, 3600)
        minutes, secondes = divmod(restant, 60)

        sys.stdout.write(
            f"\rTemps restant : {jours} j {heures:02d} h "
            f"{minutes:02d} min {secondes:02d} s"
        )
        sys.stdout.flush()
        time.sleep(1)
except KeyboardInterrupt:
    print("\n JOYEUX NOËL LA FAMILLE !")