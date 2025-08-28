# gadget.py
from pleat import Pleat

class Gadget:
    """
    Clase que representa un gadget lógico dentro de la red de pliegues.
    Un gadget es un bloque que toma pleats de entrada, aplica una operación lógica
    y produce pleats de salida.
    """

    def __init__(self, gid: str, gtype: str, inputs: list, outputs: list):
        """
        Inicializa un gadget.

        Parámetros
        ----------
        gid : str
            Identificador único del gadget.
        gtype : str
            Tipo de gadget lógico: 'NOT', 'AND', 'OR', 'NAND'.
        inputs : list[Pleat]
            Lista de pleats de entrada.
        outputs : list[Pleat]
            Lista de pleats de salida.
        """
        self.gid = gid
        self.gtype = gtype.upper()
        self.inputs = inputs
        self.outputs = outputs

        # Validar entradas/salidas según tipo
        self._validate_io()

    def _validate_io(self):
        """Valida el número de entradas y salidas del gadget."""
        if self.gtype == "NOT":
            if len(self.inputs) != 1 or len(self.outputs) != 1:
                raise ValueError("NOT debe tener 1 entrada y 1 salida")
        elif self.gtype in ("AND", "OR", "NAND"):
            if len(self.inputs) != 2 or len(self.outputs) != 1:
                raise ValueError(f"{self.gtype} debe tener 2 entradas y 1 salida")
        else:
            raise ValueError(f"Tipo de gadget no soportado: {self.gtype}")

    def evaluate(self):
        """
        Evalúa el gadget: lee entradas y escribe el valor en las salidas.
        Si alguna entrada es None, la salida será None (estado indefinido).
        """
        in_vals = [pleat.get_value() for pleat in self.inputs]

        if None in in_vals:
            self.outputs[0].set_value(None)
            return

        if self.gtype == "NOT":
            result = not in_vals[0]
        elif self.gtype == "AND":
            result = in_vals[0] and in_vals[1]
        elif self.gtype == "OR":
            result = in_vals[0] or in_vals[1]
        elif self.gtype == "NAND":
            result = not (in_vals[0] and in_vals[1])
        else:
            raise ValueError(f"Gadget desconocido: {self.gtype}")

        # Escribir en salida
        self.outputs[0].set_value(result)

    def __repr__(self):
        return f"Gadget(id={self.gid}, type={self.gtype}, inputs={[p.name for p in self.inputs]}, outputs={[p.name for p in self.outputs]})"

def test_and_gadget():
    from pleat import Pleat
    from gadget import Gadget

    a = Pleat("a")
    b = Pleat("b")
    out = Pleat("out")
    g = Gadget("g1", "AND", [a, b], [out])

    for va in [True, False]:
        for vb in [True, False]:
            a.set_value(va)
            b.set_value(vb)
            g.evaluate()
            assert out.get_value() == (va and vb)