
class Matriz:
    elementos:list

    def __init__(self, elementos):
        self.elementos = elementos

    def pintarMatriz(self):
        pintarBonito = ""
        for fila in self.elementos:
            pintarBonito += str(fila) + " \n"
        return pintarBonito

    def __str__(self):
        return self.pintarMatriz()
    def __repr__(self):
        return str(self)

    def identidad(vol):
        mAux = []
        for i in range(vol): #creo las filas correspondiente
            fila = [0] * vol
            fila[i] = 1
            mAux.append(fila)
        return mAux

    def matrizCero(vol):
        mCero = []
        for i in range(vol):
            fila = [0] * vol
            mCero.append(fila)
        return mCero
    def __add__(self, other):
        if len(self.elementos) != len(other.elementos) or len(self.elementos[0]) != len(other.elementos[0]):
            return None

        for ifila in range(len(self.elementos)):
            for icol in range(len(self.elementos[ifila])):
                self.elementos[ifila][icol] += other.elementos[ifila][icol]
        return self
    def __mul__(self, other):
        if len(self.elementos) != len(other.elementos[0]): return None # si las columnas de una es distinto de las filas de otra

        colPropias = len(self.elementos[0])
        filPropias = len(self.elementos)
        colOtras = len(other.elementos[0])
        filOtras = len(other.elementos)

        # La matriz C tendrá dimensiones (filas_A x cols_B)
        matriz_resultado = []

        # D. Triple bucle para calcular la matriz C (Resultado)

        # Bucle exterior: Itera sobre las filas de A (i)
        for i in range(filPropias):
            nueva_fila = []
            # estoy dentro de la fila (por cada fila)
            # Bucle intermedio: Itera sobre las columnas de B (j)
            for j in range(colOtras):
                # estoy en las columnas de B (estando debtro de la primera iteracion de filas de A)
                # Inicializar el elemento C[i][j] a 0 que c[i][j] es suma_productos
                suma_productos = 0
                # k va de 0 hasta colPropias (que es igual a filas_B) para iterar en la fila y multiplicar y añadir al acumulador
                # que es c[i][j] que es el suma_productos <-- para iterar tantas veces como de larga sea la fila y sacar el
                # producto resultado en c[i][j]
                for k in range(colPropias):
                    # Calcula el producto y lo suma al acumulador
                    # calcula con los distintos indices y saca lo que seria c
                    suma_productos += self.elementos[i][k] * other.elementos[k][j]
                nueva_fila.append(suma_productos)
            # Añado la fila completa a la matriz resultado
            matriz_resultado.append(nueva_fila)
        # Devolver una nueva instancia de la clase Matriz (tambien puedo devolver solo la matriz_resultado)
        return Matriz(matriz_resultado)

# PARTE EJECUTABLE
matriz = Matriz([[1,0],[2,2]])
matriz2 = Matriz([[3,1],[1,0]])
# print(f"Matriz: \n {matriz} \n Matriz cero: \n {Matriz.matrizCero(4)} \n Matriz identidad: \n {Matriz.identidad(5)}")
print(matriz * matriz2)

class Polinomio:
    coef:list

    def __init__(self, coef): # limpio para que no haya errores de exponentes al meter un 0
        for item in coef:
            if item == 0:
                coef.remove(item)
        self.coef = coef

    def convertirAPolinomio(valor):
        pol = [valor]
        return Polinomio(pol)

    def __str__(self):
        return self.pintarPolinomio()

    def pintarPolinomio(self):
        coefReverso = self.coef[::-1] # lo pongo reveso para estar ordenado de mayor a menor coef
        stringFinal = ""
        elevados = range(len(self.coef))[::-1] # una lista del mayor al menor (por eso es reversa ::-1) que va del length al 0
        # asi puedo usarlo en las iteraciones de coef para saber elevarlo
        for i in range(len(coefReverso)):
            stringFinal += str(coefReverso[i])
            if elevados[i] == 0:
                stringFinal += " "
            elif elevados[i] == 1:
                stringFinal += "x"
            else:
                stringFinal += "x**" + str(elevados[i])
            if elevados[i] >= 1: stringFinal += " + " # si va por el elevado a 1 es que es el ultimo y despyues no hay nada
            # (no se pone +)
        return stringFinal

    def computarGrado(self):
        return len(self.coef) # como no hay posibilidad de introducir 0, el len() no va a ser erroneo

    def evaluar(self, valor):
        valorfinal = 0
        valorpotencia = 1

        for i in range(len(self.coef)):
            for j in range(i):
                valorpotencia *= valor
            valorfinal += self.coef[i] * valorpotencia

        return valorfinal

pol = Polinomio([1, 2,2])
print(pol)
print(pol.computarGrado())
pol2 = Polinomio([1,2,0])
print(pol2)

print(pol2.evaluar(2))