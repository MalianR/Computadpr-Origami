# main.py
import matplotlib.pyplot as plt
import networkx as nx
import json

from pleat import Pleat
from gadget import Gadget
from network import Network


def build_half_adder():
    """
    Construye un Half-Adder usando gadgets y pleats.
    Entradas: a, b
    Salidas: sum, carry
    """
    net = Network("half_adder")

    # Entradas
    a = Pleat("a")
    b = Pleat("b")
    net.add_pleat(a)
    net.add_pleat(b)

    # Salidas
    sum_p = Pleat("sum")
    carry_p = Pleat("carry")
    net.add_pleat(sum_p)
    net.add_pleat(carry_p)

    # Intermedios
    n1 = Pleat("n1")
    n2 = Pleat("n2")
    n3 = Pleat("n3")
    net.add_pleat(n1)
    net.add_pleat(n2)
    net.add_pleat(n3)

    # Gadgets
    g1 = Gadget("g1", "AND", [a, b], [carry_p])
    g2 = Gadget("g2", "NAND", [a, b], [n1])
    g3 = Gadget("g3", "AND", [a, n1], [n2])
    g4 = Gadget("g4", "AND", [b, n1], [n3])
    g5 = Gadget("g5", "OR", [n2, n3], [sum_p])
    for g in [g1, g2, g3, g4, g5]:
        net.add_gadget(g)

    return net


def build_full_adder():
    net = Network("full_adder")
    a = Pleat("a")
    b = Pleat("b")
    cin = Pleat("cin")
    sum_p = Pleat("sum")
    cout = Pleat("cout")
    s1 = Pleat("s1")
    c1 = Pleat("c1")
    c2 = Pleat("c2")
    n1 = Pleat("n1")
    n2 = Pleat("n2")
    n3 = Pleat("n3")
    n4 = Pleat("n4")
    n5 = Pleat("n5")
    n6 = Pleat("n6")
    for p in [a, b, cin, sum_p, cout, s1, c1, c2, n1, n2, n3, n4, n5, n6]:
        net.add_pleat(p)
    # Half-adder 1: a, b -> s1, c1
    g1 = Gadget("g1", "AND", [a, b], [c1])
    g2 = Gadget("g2", "NAND", [a, b], [n1])
    g3 = Gadget("g3", "AND", [a, n1], [n2])
    g4 = Gadget("g4", "AND", [b, n1], [n3])
    g5 = Gadget("g5", "OR", [n2, n3], [s1])
    # Half-adder 2: s1, cin -> sum, c2
    g6 = Gadget("g6", "AND", [s1, cin], [c2])
    g7 = Gadget("g7", "NAND", [s1, cin], [n4])
    g8 = Gadget("g8", "AND", [s1, n4], [n5])
    g9 = Gadget("g9", "AND", [cin, n4], [n6])
    g10 = Gadget("g10", "OR", [n5, n6], [sum_p])
    # Final carry: c1 OR c2 -> cout
    g11 = Gadget("g11", "OR", [c1, c2], [cout])
    for g in [g1, g2, g3, g4, g5, g6, g7, g8, g9, g10, g11]:
        net.add_gadget(g)
    return net


def build_chain_nand(length=10):
    net = Network(f"chain_nand_{length}")
    pleats = [Pleat(f"p{i}") for i in range(length+1)]
    for p in pleats:
        net.add_pleat(p)
    for i in range(length):
        g = Gadget(f"g{i}", "NAND", [pleats[i], pleats[i]], [pleats[i+1]])
        net.add_gadget(g)
    return net


def export_network_to_json(net: Network, input_values: dict, filename="network.json"):
    data = {
        "pleats": [
            {"name": p.name, "value": input_values.get(p.name, None)}
            for p in net.pleats.values()
        ],
        "gadgets": [
            {
                "id": g.gid,
                "type": g.gtype,
                "inputs": [p.name for p in g.inputs],
                "outputs": [p.name for p in g.outputs]
            }
            for g in net.gadgets.values()
        ]
    }
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)
    print(f"Red exportada a {filename}")


def build_network_from_json(filename="network.json"):
    with open(filename, "r", encoding="utf-8") as f:
        data = json.load(f)
    net = Network("from_json")
    pleats = {}
    # Crear pleats
    for p in data["pleats"]:
        pleat = Pleat(p["name"], p.get("value", None))
        net.add_pleat(pleat)
        pleats[p["name"]] = pleat
    # Crear gadgets
    for g in data["gadgets"]:
        inputs = [pleats[n] for n in g["inputs"]]
        outputs = [pleats[n] for n in g["outputs"]]
        gadget = Gadget(g["id"], g["type"], inputs, outputs)
        net.add_gadget(gadget)
    return net


def visualize_network(net: Network):
    """
    Visualiza la red lógica con networkx + matplotlib.
    Los pleats son nodos, los gadgets son nodos con etiqueta especial.
    Colores: True=verde, False=rojo, None=amarillo.
    """
    G = nx.DiGraph()

    # Añadir nodos para pleats
    for p in net.pleats.values():
        val = p.get_value()
        if val is True:
            color = "lightgreen"
        elif val is False:
            color = "lightcoral"
        else:
            color = "gold"

        G.add_node(p.name, label=p.name, color=color, shape="circle")

    # Añadir nodos para gadgets y conexiones
    for g in net.gadgets.values():
        gnode = g.gid
        G.add_node(gnode, label=g.gtype, color="lightblue", shape="square")

        # Conectar entradas -> gadget
        for inp in g.inputs:
            G.add_edge(inp.name, gnode)

        # Conectar gadget -> salidas
        for outp in g.outputs:
            G.add_edge(gnode, outp.name)

    # Dibujar
    pos = nx.spring_layout(G, seed=42)  # layout consistente
    colors = [G.nodes[n]["color"] for n in G.nodes]
    labels = {n: G.nodes[n]["label"] for n in G.nodes}

    nx.draw(
        G,
        pos,
        with_labels=True,
        labels=labels,
        node_color=colors,
        node_size=1200,
        font_size=8,
        font_weight="bold",
        edgecolors="black",
    )
    plt.title(f"Red lógica: {net.nid}")
    plt.show()


if __name__ == "__main__":
    # Ejemplo 1: Half-Adder
    print("Ejemplo: Half-Adder")
    net = build_half_adder()
    for a_val in [False, True]:
        for b_val in [False, True]:
            net.reset()
            net.set_inputs({"a": a_val, "b": b_val})
            net.run()
            print(f"a={a_val}, b={b_val} -> sum={net.get_pleat('sum').get_value()}, carry={net.get_pleat('carry').get_value()}")
    visualize_network(net)

    # Ejemplo 2: Full-Adder
    print("\nEjemplo: Full-Adder")
    net = build_full_adder()
    for a_val in [False, True]:
        for b_val in [False, True]:
            for cin_val in [False, True]:
                net.reset()
                net.set_inputs({"a": a_val, "b": b_val, "cin": cin_val})
                net.run()
                print(f"a={a_val}, b={b_val}, cin={cin_val} -> sum={net.get_pleat('sum').get_value()}, cout={net.get_pleat('cout').get_value()}")
    visualize_network(net)

    # Ejemplo 3: Cadena de NAND (estrés visual)
    print("\nEjemplo: Cadena de NAND")
    net = build_chain_nand(15)
    net.set_inputs({"p0": True})
    net.run()
    for i in range(16):
        print(f"p{i} = {net.get_pleat(f'p{i}').get_value()}")
    visualize_network(net)
