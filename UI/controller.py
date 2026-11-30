import flet as ft
from UI.view import View
from model.model import Model

class Controller:
    def __init__(self, view: View, model: Model):
        self._view = view
        self._model = model

    def mostra_collegamenti(self, e):
        """
        Funzione che controlla prima se il valore dell'importo inserito sia valido (es. non deve essere una stringa) e
        poi popola "self._view.lista_visualizzazione" con le seguenti info
        * Numero di Filiali presenti
        * Numero di Collegamenti
        * Lista di Collegamenti che superano l'importo indicato come soglia
        """
        try:
            valore_soglia = float(self._view.importo_medio_minimo.value)

        except ValueError:
            self._view.show_alert("ERRORE: Inserire un valore soglia valido!!")
            return

        self._model.costruisci_grafo(valore_soglia)
        self._view.lista_visualizzazione.controls.clear()
        self._view.lista_visualizzazione.controls.append(ft.Text(f"Numero di Filiali: {self._model.get_num_nodes()}"))
        self._view.lista_visualizzazione.controls.append(ft.Text(f"Numero di Collegamenti: {self._model.get_num_edges()}"))

        for (index, edge) in enumerate(self._model.get_all_edges(), start=1):
            self._view.lista_visualizzazione.controls.append(ft.Text(f"{index}) [{edge[0]} -> {edge[1]}] -- "
                                                                         f"Importo medio per bonifico: € {round(self._model.G[edge[0]][edge[1]]['peso'], 2)}"))
        self._view.update()


