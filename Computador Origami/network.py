# network.py
import json
import networkx as nx
from gadget import Gadget
from pleat import Pleat

class Network:
    """
    Clase que representa una red de gadgets conectados mediante pleats.
    Permite ejecutar la propagación lógica y almacenar un historial.
    """

    def __init__(self, nid: str):
        self.nid = nid
        self.gadgets: dict[str, Gadget] = {}
        self.pleats: dict[str, Pleat] = {}
        self.history = []

    def add_pleat(self, pleat: Pleat):
        """Agrega un pleat a la red."""
        if pleat.name in self.pleats:
            raise ValueError(f"Pleat {pleat.name} ya existe en la red")
        self.pleats[pleat.name] = pleat

    def add_gadget(self, gadget: Gadget):
        """Agrega un gadget a la red."""
        if gadget.gid in self.gadgets:
            raise ValueError(f"Gadget {gadget.gid} ya existe en la red")
        self.gadgets[gadget.gid] = gadget

        # Asegurarse de que todos los pleats del gadget estén en la red
        for p in gadget.inputs + gadget.outputs:
            if p.name not in self.pleats:
                self.add_pleat(p)

    def connect(self, out_pleat_name: str, in_pleat_name: str):
        """
        Conecta la salida de un pleat a la entrada de otro pleat (alias).
        Útil para aliasar señales o conectar módulos.
        """
        if out_pleat_name not in self.pleats or in_pleat_name not in self.pleats:
            raise ValueError("Pleat no encontrado para conectar")
        # En este modelo, simplemente igualamos referencias
        self.pleats[in_pleat_name] = self.pleats[out_pleat_name]

    def set_inputs(self, values: dict):
        """
        Fija los valores iniciales de los pleats de entrada.
        """
        for name, val in values.items():
            if name not in self.pleats:
                raise ValueError(f"Pleat {name} no existe en la red")
            self.pleats[name].set_value(val)

    def _build_dependency_graph(self):
        G = nx.DiGraph()
        for gid, gadget in self.gadgets.items():
            for inp in gadget.inputs:
                G.add_edge(inp.name, gid)
            for out in gadget.outputs:
                G.add_edge(gid, out.name)
        return G

    def _topological_order(self):
        G = self._build_dependency_graph()
        try:
            order = list(nx.topological_sort(G))
        except nx.NetworkXUnfeasible:
            raise RuntimeError("Ciclo de dependencias en la red")
        # Solo gadgets en orden
        return [n for n in order if n in self.gadgets]

    def run(self, log: bool = False, max_steps: int = 3):
        """
        Ejecuta la propagación lógica de la red en orden topológico.
        Propaga hasta que los valores sean estables o hasta max_steps.
        """
        order = self._topological_order()
        prev_state = None
        for step in range(max_steps):
            snapshot = {}
            for gid in order:
                gadget = self.gadgets[gid]
                gadget.evaluate()
                snapshot[gid] = {
                    "inputs": [p.get_value() for p in gadget.inputs],
                    "outputs": [p.get_value() for p in gadget.outputs],
                }
            if log:
                self.history.append(snapshot)
            # Chequeo de estabilidad
            current_state = {p: pleat.get_value() for p, pleat in self.pleats.items()}
            if prev_state is not None and current_state == prev_state:
                break
            prev_state = current_state.copy()

    def save_log(self, filename: str = "propagation_log.json"):
        """Guarda el historial de propagación en un archivo JSON."""
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(self.history, f, indent=4)
        print(f"Historial de propagación guardado en {filename}")

    def reset(self):
        """Reinicia los valores de todos los pleats a None y limpia el historial."""
        for pleat in self.pleats.values():
            pleat.set_value(None)
        self.history = []

    def get_pleat(self, name: str) -> Pleat:
        """Devuelve el pleat por nombre."""
        return self.pleats[name]

    def get_output_values(self, names: list[str]) -> dict:
        """Devuelve los valores de salida de los pleats dados."""
        return {name: self.pleats[name].get_value() for name in names}

    def __repr__(self):
        return f"Network(id={self.nid}, gadgets={list(self.gadgets.keys())}, pleats={list(self.pleats.keys())})"

    def export_log(self, filepath: str):
        """Exporta el historial de propagación a un archivo JSON."""
        if not self.history:
            print("No hay historial de propagación para exportar.")
            return

        with open(filepath, "w") as f:
            json.dump(self.history, f, indent=4)

        print(f"Historial exportado a {filepath}")



