from dataclasses import dataclass

@dataclass
class Collegamento:
    id_f1: int
    id_f2: int
    somma_bonifici: float
    num_bonifici: int

    def calcola_importo_medio(self):
        if self.num_bonifici > 0:
            return float(self.somma_bonifici/self.num_bonifici)
        else:
            return 0
    def __str__(self):
        return f"{self.id_f1} --> {self.id_f2}: somma_importi= {self.somma_bonifici}€, num_bonifici= {self.num_bonifici}"


