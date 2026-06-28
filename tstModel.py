from model.model import Model

myModel = Model()
myModel.buildGraph(2021, 10)
nodes, edges = myModel.getGraphDetails()
print(f"Nodi: {len(nodes)}, Archi: {len(edges)}")
for node in nodes:
    print(f"{node}: {node.Quantity}")

print("===========================================================================")

bestFive = myModel.getHeavyEdges()
for u, v, data in bestFive:
    print(f"{u} --> {v}: {data['weight']}")

print("===========================================================================")

influence = myModel.getMaxInfluence()
for infl in influence:
    print(f"{infl[0]}: {infl[1]}")

print("===========================================================================")

bestPath, bestvalue = myModel.handlePath(2, 3)
print(f"Peso del miglior cammino trovato: {bestvalue}")
for i in range(len(bestPath)-1):
    n1 = bestPath[i]
    n2 = bestPath[i+1]
    print(f"{n1} --> {n2}: {myModel.getScore(n1, n2)}")

print("===========================================================================")

for node in bestPath:
    print(f"{node}: {node.Quantity}")