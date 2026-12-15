import networkx as nx
import copy

from database import dao

class Model:
    def __init__(self):
        """Definire le strutture dati utili"""
        # TODO

        self.G = nx.Graph()

        self._magazzini = {}

        self._fattori = {"autostrada": 1.0, "statale": 1.5, "sterrata": 2.0}


        self._cammino_minimo = []
        self._peso_minimo = 0



    def build_weighted_graph(self, year: int):
        """
        Costruisce il grafo pesato dei magazzini considerando solo le rotte con campo `anno` <= year passato
        come argomento.
        Il peso del grafo è dato dal prodotto "distanza * fattore_strada"
        """
        # TODO

        self.G = nx.Graph()

        magazzini = dao.DAO.get_all_magazzini()
        rotte = dao.DAO.get_all_rotte(year)

        if magazzini is None or rotte is None:
            return



        self._magazzini = {}
        for magazzino in magazzini:
            self._magazzini[magazzino.id] = magazzino



        # Aggiungo gli archi: i nodi estremi vengono creati automaticamente da add_edge,
        # quindi entrano solo i magazzini collegati da almeno una rotta
        for rotta in rotte:
            m1 = self._magazzini[rotta.id_magazzino1]
            m2 = self._magazzini[rotta.id_magazzino2]
            peso = rotta.distanza * self._fattori[rotta.tipo_strada]
            self.G.add_edge(m1, m2, weight=peso)

    def get_edges_weight_min_max(self):
        """
        Restituisce min e max peso degli archi nel grafo
        :return: il peso minimo degli archi nel grafo
        :return: il peso massimo degli archi nel grafo
        """
        # TODO

        if self.G.number_of_edges() == 0:
            return None

        pesi = []

        for u, v, dati in self.G.edges(data=True):
            pesi.append(dati["weight"])

        return min(pesi), max(pesi)

    def count_edges_by_threshold(self, soglia):
        """
        Conta il numero di archi con peso < soglia e > soglia
        :param soglia: soglia da considerare nel conteggio degli archi
        :return minori: archi con peso < soglia
        :return maggiori: archi con peso > soglia
        """
        # TODO
        minori = 0
        maggiori = 0
        for u, v, dati in self.G.edges(data=True):
            if dati["weight"] < soglia:
                minori += 1
            elif dati["weight"] > soglia:
                maggiori += 1
        return minori, maggiori










    """Implementare la parte di ricerca del cammino minimo"""
    # TODO

    def get_cammino_minimo(self, soglia):

        self._cammino_minimo = []
        self._peso_minimo = 0

        for nodo in self.G.nodes:
            self._ricorsione([nodo], soglia)

        return self._cammino_minimo, self._peso_minimo





    def _ricorsione(self, parziale, soglia):

        if len(parziale) == 3:
            peso = self._calcola_peso(parziale)
            if len(self._cammino_minimo) == 0 or peso < self._peso_minimo:
                self._peso_minimo = peso
                self._cammino_minimo = copy.deepcopy(parziale)
            return

        ultimo = parziale[-1]

        for vicino in self.G.neighbors(ultimo):
            if vicino not in parziale and self.G[ultimo][vicino]["weight"] > soglia:
                parziale.append(vicino)
                self._ricorsione(parziale, soglia)
                parziale.pop()




    def _calcola_peso(self, parziale):

        peso_totale = 0

        for i in range(len(parziale) - 1):
            u = parziale[i]
            v = parziale[i + 1]
            peso_totale += self.G[u][v]["weight"]

        return peso_totale
