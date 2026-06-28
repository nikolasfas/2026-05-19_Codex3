import copy
import math

import networkx as nx
from flet_core.icons import TRENDING_UP

from database.DAO import DAO


class Model:
    def __init__(self):
        self._genres = []
        self._idMapG = {}
        self._graph = nx.DiGraph()

    def getAllYears(self):
        years = DAO.getAllYears()
        return years

    def getScore(self, n1, n2):
        return self._graph[n1][n2]['weight']

    def handlePath(self, start_id, L):

        start = self._idMapG[start_id]
        parziale = [start]

        self._bestPath =  []
        self._bestValue = 0

        self._ricorsione(parziale, L, math.inf, 0)

        return self._bestPath, self._bestValue


    def _ricorsione(self, parziale, L, currentValue, totValue):

        if len(parziale) <= L+1:

            if len(parziale) > len(self._bestPath):
                if totValue > self._bestValue:
                    self._bestValue = totValue
                    self._bestPath = copy.deepcopy(parziale)

            for succ in self._graph.successors(parziale[-1]):
                if succ not in parziale:

                    newValue = self._graph[parziale[-1]][succ]['weight']
                    if newValue < currentValue:
                        if succ.Quantity > parziale[-1].Quantity:

                            parziale.append(succ)
                            self._ricorsione(parziale, L, newValue, totValue+newValue)
                            parziale.pop()


    def getMaxInfluence(self):
        influenze = []

        for node in self._graph.nodes:
            weightExt = 0
            for u, v, data in self._graph.out_edges(node, data=True):
                weightExt += data['weight']
            weightInt = 0
            for u, v, data in self._graph.in_edges(node, data=True):
                weightInt += data['weight']

            influenza = weightExt - weightInt
            influenze.append((node, influenza))

        influenze.sort(key=lambda x: x[1], reverse=True)
        return influenze


    def getHeavyEdges(self):

        edges = list(self._graph.edges(data=True))
        edges.sort(key=lambda x: x[2]['weight'], reverse=True)

        return edges[:5]

    def getGraphDetails(self):
        nodes = self._graph.nodes
        edges = self._graph.edges

        return nodes, edges

    def buildGraph(self, year, S):
        self._genres.clear()

        self._genres = DAO.getAllGenres(year, S)
        for genre in self._genres:
            self._idMapG[genre.GenreId] = genre

        self._graph.add_nodes_from(self._genres)

        for genre in self._genres:
            invoices = DAO.getAllInvoices(year, genre.GenreId)
            genre.Invoices.extend(invoices)

        nodes = list(self._graph.nodes)
        for i in range(len(nodes)):
            n1 = nodes[i]
            q1 = n1.Quantity

            for j in  range(i+1, len(nodes)):
                n2 = nodes[j]
                q2 = n2.Quantity

                commonInvoices = set(n1.Invoices) & set(n2.Invoices)

                if len(commonInvoices) >= 1:

                    if q1 < q2:
                        self._graph.add_edge(n1, n2, weight = len(commonInvoices))
                    elif q1 > q2:
                        self._graph.add_edge(n2, n1, weight = len(commonInvoices))
                    else:
                        self._graph.add_edge(n1, n2, weight=len(commonInvoices))
                        self._graph.add_edge(n2, n1, weight=len(commonInvoices))




