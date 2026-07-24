# Computador-Origami
  Este proyecto implementa un simulador de cómputo por pliegues inspirado en el origami.
  Los pleats (pliegues) representan señales booleanas, y los gadgets son patrones de pliegue que implementan puertas lógicas (AND, OR, NOT, NAND).
  Las redes (Network) permiten conectar pleats y gadgets para formar circuitos lógicos más complejos (como half-adder y full-adder).

# Requerimientos Funcionales
  
  ✔ Representar pleats como portadores de señales booleanas (True, False) o indefinidas (None).
  ✔ Definir gadgets lógicos con validación de entradas y salidas:
    
    NOT → 1 entrada, 1 salida
    
    AND, OR, NAND → 2 entradas, 1 salida
  
  ✔ Implementar una red de cómputo (Network) que:
  
    Permite agregar pleats y gadgets.
    
    Ejecuta la propagación lógica en orden topológico.
    
    Detecta ciclos de dependencias y lanza error.
    
    Soporta reset, historial de propagación y exportación a JSON.
  
  ✔ Construcción de circuitos clásicos:
  
    Half-Adder → suma de un bit sin acarreo.
    
    Full-Adder → suma de un bit con acarreo.
    
    Cadenas de NAND para pruebas de estrés.
  
  ✔ Visualización gráfica de redes lógicas con networkx + matplotlib.
  ✔ Pruebas unitarias (unittest) para verificar la corrección de la simulación.

# Instalación

Clona este repositorio y asegúrate de tener Python 3.10+:
```bash
git clone https://github.com/Julian-Rincon/Computador-Origami.git
cd Computador-Origami
pip install -r requirements.txt
```
Dependencias principales:
  matplotlib 
  networkx

# Ejecución

  Ejecuta el archivo principal:
    ```bash
    python main.py
    ```
  Esto correrá tres ejemplos:
  
  - Ejemplo 1: Half-Adder
     ```bash
    a=False, b=False -> sum=False, carry=False
    a=False, b=True  -> sum=True,  carry=False
    a=True,  b=False -> sum=True,  carry=False
    a=True,  b=True  -> sum=False, carry=True
    ```
    Incluye una visualización de la red lógica.
  
  - Ejemplo 2: Full-Adder
     ```bash
    a=False, b=True, cin=True -> sum=False, cout=True
    a=True,  b=True, cin=True -> sum=True,  cout=True
    ...
    ```
  -Ejemplo 3: Cadena de NAND
    Muestra cómo un valor se propaga a través de una cadena de puertas NAND.

# Pruebas de Computación

  El proyecto incluye pruebas unitarias en tests.py.
  
  Ejecutar pruebas:
  ```bash
  python -m unittest tests.py
 ```
  Cubre:
  
    - Evaluación de cada gadget (AND, OR, NOT, NAND).
    
    - Propagación de valores indefinidos (None).
    
    - Construcción correcta de un Half-Adder.
    
    - Detección de ciclos en la red.
    
    - Redes grandes para pruebas de estrés.
    
    - Estabilización de propagación.

# Visualización

  Cada red lógica se puede visualizar con matplotlib.
  Los colores de los nodos representan el valor lógico:
  
    🟢 True
    
    🔴 False
    
    🟡 None
    
    🔵 Gadgets lógicos

# Estructura del Proyecto
  ```bash
  ├── pleat.py      # Clase Pleat (representa un pliegue con valor booleano)
  ├── gadget.py     # Clase Gadget (implementa puertas lógicas)
  ├── network.py    # Clase Network (gestiona la red de pleats y gadgets)
  ├── main.py       # Ejemplos de uso (Half-Adder, Full-Adder, cadena de NAND)
  ├── tests.py      # Pruebas unitarias
  ```

# Autores

  - Julian Rincón
  
  - Paula Caballero

