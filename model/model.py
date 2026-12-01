from database.dao import DAO
import networkx as nx
from model.collegamento import Collegamento

class Model:
    def __init__(self):
        self._nodes = None # lista dei nodi (oggetti di tipo Filiale)
        self._edges = None #lista degli edges tra le filiali (oggetti di tipo Collegamento)
        self.G = None

        # creo due dizionari per semplicità di accesso ai nodi (filiali) e ai collegamenti tra nodi
        self.dizionario_filiali = {}  # key: id_filiale, value: il corrisp oggetto di tipo Filiale
        self.dizionario_edges = {}  # key: (id_f1, id_f2), value: il corrisp oggetto di tipo Collegamento

    def costruisci_grafo(self, threshold):
        """
        Costruisce il grafo (self.G) inserendo tutte le Filiali (i nodi) presenti e filtrando i Collegamenti con
        importo medio per bonifico >= threshold (euro)
        """
        self.G = nx.Graph()

        # se ho già letto i nodi (filiali) dal db evito di rifare l'operazione
        if self._nodes is None:
            self._nodes = DAO.read_all_filiali()
            for n in self._nodes:
                # popolo il dizionario di filiali
                self.dizionario_filiali[n.id] = n

        self.G.add_nodes_from(self._nodes) # popolo il grafo coi nodi (lista di autori)

        # popolo self.dizionario_edges (e la lista di edges) con tutti i collegamenti tra filiali
        # (se non già fatto)
        if self._edges is None:
            self.get_collegamenti()

        for (id_f1, id_f2) in self.dizionario_edges:
            # calcolo l'importo medio relativo al collegamento tra quella coppia di filiali
            importo_medio = self.dizionario_edges[(id_f1, id_f2)].calcola_importo_medio()
            # Se supera la soglia aggiungo un edge al grafo
            if importo_medio >= threshold:
                (f1, f2) = (self.dizionario_filiali[id_f1], self.dizionario_filiali[id_f2])
                self.G.add_edge(f1, f2, peso = importo_medio)

        print(self.G)

    # Funzione che popola il self.dizionario_edges e la lista self._edges
    def get_collegamenti(self):

        # chiedo al DAO di fornirmi tutti gli oggetti di tipo Bonifico letti dal db cosi da potermi creare
        # gli oggetti Collegamento tra le filiali
        bonifici = DAO.read_all_bonifici()
        for b in bonifici:
            # uso la funzione sorted() sulla lista dei 2 id_filiali interessate da quel bonifico cosi da
            # considerare entrambe le direzioni  id_f1 -> id_f2 e id_f2 -> id_f1
            # (nel dizionario_edges (id_f1, id_f2) tiene conto dei bonifici effettuati in entrambe le direzioni)

            (id_f1, id_f2) = sorted([b.id_filiale_origine, b.id_filiale_destinazione])
            if (id_f1, id_f2) in self.dizionario_edges:
                self.dizionario_edges[(id_f1, id_f2)].somma_bonifici += float(b.importo)
                self.dizionario_edges[(id_f1, id_f2)].num_bonifici += 1
            else:
                collegamento = Collegamento(id_f1=id_f1, id_f2=id_f2, somma_bonifici=float(b.importo), num_bonifici=1)
                self.dizionario_edges[(id_f1, id_f2)] = collegamento

        self._edges = self.dizionario_edges.values()
        print("--------------COLLEGAMENTI TRA FILIALI----------------------------")
        for edge in self._edges:
            print(f"{edge} --- IMPORTO MEDIO: {round(edge.calcola_importo_medio(), 2)}€")
        print("------------------------------------------------------------------")


    def get_num_edges(self):
        """
        Restituisce il numero di Collegamenti (edges) del grafo
        :return: numero di edges del grafo
        """
        return len(self.G.edges)

    def get_num_nodes(self):
        """
        Restituisce il numero di Filiali (nodi) del grafo
        :return: numero di nodi del grafo
        """
        return len(self.G.nodes)

    def get_all_edges(self):
        """
        Restituisce tutti i Collegamenti (gli edges) con i corrispondenti pesi
        :return: gli edges del grafo con gli attributi (il weight)
        """
        print("-----------ARCHI DEL GRAFO-------------------------------------")
        for edge in self.G.edges:
            print(f"[{edge[0]}, {edge[1]}]: PESO={round(self.G[edge[0]][edge[1]]["peso"], 2)}")
        print("---------------------------------------------------------------")
        return self.G.edges

