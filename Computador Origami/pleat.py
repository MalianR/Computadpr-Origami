# pleat.py
class Pleat:
    """
    Clase que representa un pliegue (pleat) en el modelo de cómputo por pliegues.
    Un pleat es una "tira de papel" que porta una señal booleana (True/False)
    o un valor indefinido (None).
    """

    def __init__(self, name: str, value=None):
        """
        Inicializa un Pleat.

        Parámetros
        ----------
        name : str
            Nombre único del pleat (identificador en la red).
        value : bool | None, opcional
            Valor inicial de la señal. Puede ser True, False o None (indefinido).
        """
        self.name = name
        self.value = value

    def set_value(self, value):
        """
        Asigna un valor booleano o None al pleat.
        
        Parámetros
        ----------
        value : bool | None
            Valor de la señal.
        """
        if value not in (True, False, None):
            raise ValueError(f"Valor inválido para pleat {self.name}: {value}")
        self.value = value

    def get_value(self):
        """
        Devuelve el valor actual del pleat.
        
        Returns
        -------
        bool | None
        """
        return self.value

    def __repr__(self):
        return f"Pleat(name={self.name}, value={self.value})"
