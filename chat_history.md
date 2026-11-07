# Resumen de Clase: Búsqueda Binaria, Recorrido y Manipulación de Listas "A Mano"

**Materia:** Introducción a la Programación  
**Contenido:** Búsqueda Binaria, Formas de Recorrer Listas, Algoritmos Manuales para Parciales, Manipulación y Ordenamiento  
**Fecha:** Noviembre 2026  

---

## Índice de Contenidos

1. [Búsqueda Binaria](#1-búsqueda-binaria)
   - [Requisito fundamental](#requisito-fundamental)
   - [Analogía práctica](#analogía-práctica)
   - [Funcionamiento paso a paso](#funcionamiento-paso-a-paso)
   - [Implementación iterativa en Python](#implementación-iterativa-en-python)
   - [Eficiencia: Búsqueda Binaria vs. Secuencial](#eficiencia-búsqueda-binaria-vs-secuencial)
   - [Traza / Prueba de escritorio](#traza--prueba-de-escritorio)
   - [Implementación recursiva](#implementación-recursiva)
   - [Errores comunes en exámenes](#errores-comunes-en-exámenes)
2. [Cómo Recorrer una Lista en Python](#2-cómo-recorrer-una-lista-en-python)
   - [Por elemento directo](#por-elemento-directo)
   - [Por índice con range(len())](#por-índice-con-rangelen)
   - [Con índice y elemento a la vez (enumerate)](#con-índice-y-elemento-a-la-vez-enumerate)
   - [Con bucle while](#con-bucle-while)
   - [Recorridos invertidos (de atrás hacia adelante)](#recorridos-invertidos-de-atrás-hacia-adelante)
   - [Tabla comparativa](#tabla-comparativa)
3. [Alternativas a `range(len(lista) - 1, -1, -1)`](#3-alternativas-a-rangelenlista---1--1--1)
   - [Con reversed()](#con-reversed)
   - [Con rebanado (slicing) [::-1]](#con-rebanado-slicing--1)
   - [Con índices negativos](#con-índices-negativos)
   - [Con bucle while](#con-bucle-while-1)
   - [Modificación en el lugar con .reverse()](#modificación-en-el-lugar-con-reverse)
4. [Algoritmos "A Mano" para Parciales Universitarios](#4-algoritmos-a-mano-para-parciales-universitarios)
   - [¿Por qué los docentes prohíben funciones predefinidas?](#por-qué-los-docentes-prohíben-funciones-predefinidas)
   - [Recorrido inverso con while](#recorrido-inverso-con-while)
   - [Recorrido con cálculo de índice matemático `n - 1 - i`](#recorrido-con-cálculo-de-índice-matemático-n---1---i)
   - [Invertir una lista en su lugar (Algoritmo de Dos Punteros)](#invertir-una-lista-en-su-lugar-algoritmo-de-dos-punteros)
   - [Kit de supervivencia de algoritmos a mano](#kit-de-supervivencia-de-algoritmos-a-mano)
5. [Sacar el Último Elemento y Pasarlo a Otra Lista a Mano](#5-sacar-el-último-elemento-y-pasarlo-a-otra-lista-a-mano)
   - [Implementación manual sin `.pop()`](#implementación-manual-sin-pop)
   - [Uso de `del`](#uso-de-del)
   - [Función reutilizable con validación](#función-reutilizable-con-validación)
   - [Vaciado de lista estilo Pila (Stack)](#vaciado-de-lista-estilo-pila-stack)
6. [Operaciones Avanzadas "A Mano"](#6-operaciones-avanzadas-a-mano)
   - [`insert()` manual](#insert-manual)
   - [`split()` manual (separar frase en palabras)](#split-manual-separar-frase-en-palabras)
   - [`join()` manual (unir palabras en un string)](#join-manual-unir-palabras-en-un-string)
   - [Ordenamiento Burbuja (Bubble Sort) y conexión con Búsqueda Binaria](#ordenamiento-burbuja-bubble-sort-y-conexión-con-búsqueda-binaria)

---

## 1. Búsqueda Binaria

### Requisito fundamental
Para poder aplicar búsqueda binaria, **la lista DEBE estar previamente ordenada** (por ejemplo, de menor a mayor). Si la lista está desordenada, este método **no funciona** y se debe usar búsqueda secuencial.

### Analogía práctica
Es similar a buscar una palabra en un **diccionario**:
1. No se lee desde la letra A hoja por hoja.
2. Se abre el diccionario justo al medio.
3. Se mira la palabra de esa página:
   - Si es la buscada, finaliza la búsqueda.
   - Si la palabra buscada va antes alfabéticamente, se descarta toda la mitad derecha.
   - Si va después, se descarta la mitad izquierda.
4. Se repite el proceso partiendo a la mitad la sección restante.

### Funcionamiento paso a paso
Se utilizan dos variables de posición (punteros o índices):
- `inicio`: primer índice del rango (inicialmente `0`).
- `fin`: último índice del rango (inicialmente `len(lista) - 1`).

En cada iteración:
1. Se calcula el punto medio con división entera: `medio = (inicio + fin) // 2`.
2. Se compara el elemento del medio con el buscado:
   - **`lista[medio] == buscado`**: elemento encontrado en la posición `medio`.
   - **`buscado < lista[medio]`**: se descarta la mitad derecha moviendo `fin = medio - 1`.
   - **`buscado > lista[medio]`**: se descarta la mitad izquierda moviendo `inicio = medio + 1`.
3. El ciclo continúa mientras `inicio <= fin`. Si se cruzan (`inicio > fin`), el elemento no se encuentra en la lista (se devuelve `-1`).

### Implementación iterativa en Python

```python
def busqueda_binaria(lista, buscado):
    inicio = 0
    fin = len(lista) - 1

    while inicio <= fin:
        medio = (inicio + fin) // 2

        if lista[medio] == buscado:
            return medio  # Elemento encontrado
        elif buscado < lista[medio]:
            fin = medio - 1  # Buscar en mitad izquierda
        else:
            inicio = medio + 1  # Buscar en mitad derecha

    return -1  # No encontrado


# Ejemplo de uso:
numeros = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]  # Lista ordenada
pos = busqueda_binaria(numeros, 23)
print(f"Posición encontrada: {pos}")  # Salida: 5
```

### Eficiencia: Búsqueda Binaria vs. Secuencial

Para una lista de **1.000.000 de elementos**:
- **Búsqueda secuencial (lineal):** en el peor de los casos realiza **1.000.000 de comparaciones** ($O(n)$).
- **Búsqueda binaria:** como divide el espacio de búsqueda por 2 en cada paso, en el peor de los casos solo realiza **20 comparaciones** ($O(\log_2 n)$).

### Traza / Prueba de escritorio
Búsqueda del número **`27`** en la lista: `[3, 7, 10, 14, 18, 21, 27, 35, 42]` (9 elementos, índices de 0 a 8).

| Paso | `inicio` | `fin` | `medio = (inicio + fin) // 2` | `lista[medio]` | Comparación | Acción |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **1** | 0 | 8 | `(0 + 8) // 2 = 4` | `18` | `27 > 18` | `inicio = medio + 1 = 5` |
| **2** | 5 | 8 | `(5 + 8) // 2 = 6` | `27` | `27 == 27` | **¡Encontrado en índice 6!** |

### Implementación recursiva

```python
def busqueda_binaria_recursiva(lista, buscado, inicio, fin):
    if inicio > fin:
        return -1  # Caso base: no encontrado

    medio = (inicio + fin) // 2

    if lista[medio] == buscado:
        return medio  # Caso base: encontrado
    elif buscado < lista[medio]:
        return busqueda_binaria_recursiva(lista, buscado, inicio, medio - 1)
    else:
        return busqueda_binaria_recursiva(lista, buscado, medio + 1, fin)
```

### Errores comunes en exámenes
1. **Usar división con barra simple `/`:** produce números decimales (`float`), causando error `TypeError: list indices must be integers`. Usar siempre `// 2`.
2. **Poner condición `inicio < fin` en lugar de `inicio <= fin`:** cuando queda un único elemento por revisar, el bucle frena prematuramente.
3. **Olvidar el `+ 1` o `- 1` al ajustar los límites:** escribir `fin = medio` o `inicio = medio` genera bucles infinitos.

---

## 2. Cómo Recorrer una Lista en Python

### Por elemento directo
Se utiliza cuando únicamente interesa el valor y no su posición:

```python
numeros = [10, 20, 30, 40]
for num in numeros:
    print(num)
```

### Por índice con `range(len())`
Se utiliza cuando se requiere la posición (`i`), para modificar la lista original (`lista[i] = valor`) o para comparar elementos contiguos (`lista[i]` con `lista[i+1]`):

```python
numeros = [10, 20, 30, 40]
for i in range(len(numeros)):
    print(f"Índice: {i}, Valor: {numeros[i]}")
```

### Con índice y elemento a la vez (`enumerate`)
Forma estándar y legible en Python para obtener simultáneamente índice y elemento:

```python
frutas = ["manzana", "banana", "pera"]
for indice, fruta in enumerate(frutas):
    print(f"{indice}: {fruta}")
```

### Con bucle `while`
Útil cuando el avance o corte depende de condiciones dinámicas:

```python
numeros = [10, 20, 30, 40]
i = 0
while i < len(numeros):
    print(numeros[i])
    i += 1
```

### Recorridos invertidos (de atrás hacia adelante)
- **Con `range` de 3 argumentos:** `for i in range(len(lista) - 1, -1, -1):`
- **Con `reversed()`:** `for elemento in reversed(lista):`

### Tabla comparativa

| Caso de Uso | Estructura recomendada | Ejemplo |
| :--- | :---: | :--- |
| Solo lectura de datos | `for x in lista:` | Sumas, conteos, máximos/mínimos |
| Modificar o comparar posiciones vecinas | `for i in range(len(lista)):` | Ordenamiento, asignación por índice |
| Saber índice y valor juntos | `for i, x in enumerate(lista):` | Menús numerados, listados |
| Salida condicional anticipada | `while i < len(lista):` | Búsquedas manuales |

---

## 3. Alternativas a `range(len(lista) - 1, -1, -1)`

La expresión `range(len(lista) - 1, -1, -1)` resulta propensa a errores por la presencia de tres argumentos negativos. Existen múltiples alternativas:

### Con `reversed()`
- Solo valores:
  ```python
  for elemento in reversed(lista):
      print(elemento)
  ```
- Con índices invertidos:
  ```python
  for i in reversed(range(len(lista))):
      print(i, lista[i])
  ```

### Con rebanado (slicing) `[::-1]`
Crea una copia invertida de la lista:
```python
for elemento in lista[::-1]:
    print(elemento)
```

### Con índices negativos
En Python `lista[-1]` es el último, `lista[-2]` el penúltimo:
```python
for i in range(1, len(lista) + 1):
    print(lista[-i])
```

### Con bucle `while`
```python
i = len(lista) - 1
while i >= 0:
    print(lista[i])
    i -= 1
```

### Modificación en el lugar con `.reverse()`
Invierte la lista original sin crear copias:
```python
lista.reverse()
```

---

## 4. Algoritmos "A Mano" para Parciales Universitarios

### ¿Por qué los docentes prohíben funciones predefinidas?
En cátedras de Introducción a la Programación se evalúa la **lógica algorítmica fundamental**: el manejo de bucles, acumuladores, contadores, banderas (flags) y control de índices. Por ello, funciones como `.reverse()`, `reversed()`, `.index()`, `.count()`, `.pop()`, `min()`, `max()` o `sum()` suelen estar prohibidas.

### Recorrido inverso con `while`
La alternativa más clara y robusta para evitar confusiones de sintaxis en hoja o examen:

```python
numeros = [10, 20, 30, 40]
i = len(numeros) - 1

while i >= 0:
    print("Índice:", i, "Valor:", numeros[i])
    i -= 1
```

### Recorrido con cálculo de índice matemático `n - 1 - i`
Permite usar un `for` que va hacia adelante de forma natural:

$$\text{indice\_invertido} = \text{len(lista)} - 1 - i$$

```python
numeros = [10, 20, 30, 40]
n = len(numeros)

for i in range(n):
    idx_invertido = n - 1 - i
    print(f"Posición invertida {idx_invertido}: {numeros[idx_invertido]}")
```

### Invertir una lista en su lugar (Algoritmo de Dos Punteros)
Inversión directa sin generar una nueva lista:

```python
def invertir_lista_a_mano(lista):
    inicio = 0
    fin = len(lista) - 1

    while inicio < fin:
        # Intercambio mediante variable auxiliar
        aux = lista[inicio]
        lista[inicio] = lista[fin]
        lista[fin] = aux

        inicio += 1
        fin -= 1

    return lista
```

### Kit de supervivencia de algoritmos a mano

#### 1. `mi_index(lista, buscado)` (Reemplazo manual de `.index()`)
```python
def mi_index(lista, buscado):
    for i in range(len(lista)):
        if lista[i] == buscado:
            return i
    return -1
```

#### 2. `mi_count(lista, buscado)` (Reemplazo manual de `.count()`)
```python
def mi_count(lista, buscado):
    contador = 0
    for elemento in lista:
        if elemento == buscado:
            contador += 1
    return contador
```

#### 3. `mi_sum(lista)` y `mi_promedio(lista)`
```python
def mi_sum(lista):
    total = 0
    for num in lista:
        total += num
    return total

def mi_promedio(lista):
    if len(lista) == 0:
        return 0
    return mi_sum(lista) / len(lista)
```

#### 4. `mi_max_min(lista)` (Manejo correcto de inicialización)
*Nunca inicializar en `0`, ya que fallaría con listas de números exclusivamente negativos.*
```python
def mi_max_min(lista):
    if len(lista) == 0:
        return None, None

    maximo = lista[0]
    minimo = lista[0]

    for num in lista:
        if num > maximo:
            maximo = num
        if num < minimo:
            minimo = num

    return maximo, minimo
```

#### 5. `eliminar_primero(lista, valor)` (Reemplazo de `.remove()`)
```python
def eliminar_primero(lista, valor_a_eliminar):
    nueva_lista = []
    ya_eliminado = False

    for elemento in lista:
        if elemento == valor_a_eliminar and not ya_eliminado:
            ya_eliminado = True
        else:
            nueva_lista.append(elemento)

    return nueva_lista
```

#### 6. `quitar_duplicados(lista)` (Sin utilizar `set()`)
```python
def quitar_duplicados(lista):
    unicos = []
    for elemento in lista:
        ya_esta = False
        for u in unicos:
            if u == elemento:
                ya_esta = True
                break
        if not ya_esta:
            unicos.append(elemento)
    return unicos
```

#### 7. `esta_ordenada(lista)` (Verificación con bandera)
```python
def esta_ordenada(lista):
    for i in range(len(lista) - 1):
        if lista[i] > lista[i + 1]:
            return False
    return True
```

---

## 5. Sacar el Último Elemento y Pasarlo a Otra Lista a Mano

Simular la operación `.pop()` requiere tres pasos:
1. Leer el último elemento: `ultimo = lista[len(lista) - 1]`.
2. Agregarlo a la lista de destino con `.append()`.
3. Rearmar la lista de origen copiando todos los elementos salvo el último.

### Implementación manual sin `.pop()`

```python
origen = [10, 20, 30, 40]
destino = []

# 1. Guardar el último
ultimo = origen[len(origen) - 1]

# 2. Agregar a la otra lista
destino.append(ultimo)

# 3. Quitar el último de origen a mano
nuevo_origen = []
for i in range(len(origen) - 1):
    nuevo_origen.append(origen[i])

origen = nuevo_origen

print("Origen:", origen)    # [10, 20, 30]
print("Destino:", destino)  # [40]
```

### Uso de `del`
Si la cátedra permite la instrucción nativa `del`:
```python
ultimo = origen[len(origen) - 1]
destino.append(ultimo)
del origen[len(origen) - 1]
```

### Función reutilizable con validación
```python
def pasar_ultimo(origen, destino):
    if len(origen) == 0:
        return origen

    ultimo = origen[len(origen) - 1]
    destino.append(ultimo)

    nuevo_origen = []
    for i in range(len(origen) - 1):
        nuevo_origen.append(origen[i])

    return nuevo_origen
```

### Vaciado de lista estilo Pila (Stack)
Permite invertir una lista completa vaciando la original:

```python
original = [10, 20, 30, 40]
invertida = []

while len(original) > 0:
    ultimo = original[len(original) - 1]
    invertida.append(ultimo)
    
    aux = []
    for i in range(len(original) - 1):
        aux.append(original[i])
    original = aux

print("Invertida:", invertida)  # [40, 30, 20, 10]
```

---

## 6. Operaciones Avanzadas "A Mano"

### `insert()` manual
Inserta un elemento en una posición específica reorganizando la lista:

```python
def mi_insert(lista, posicion, nuevo_elemento):
    nueva_lista = []
    if posicion >= len(lista):
        for elem in lista:
            nueva_lista.append(elem)
        nueva_lista.append(nuevo_elemento)
        return nueva_lista

    for i in range(len(lista)):
        if i == posicion:
            nueva_lista.append(nuevo_elemento)
        nueva_lista.append(lista[i])

    return nueva_lista
```

### `split()` manual (separar frase en palabras)
Combina la técnica del string acumulador con la lista acumuladora:

```python
def separar_palabras(frase):
    palabras = []
    palabra_actual = ""

    for caracter in frase:
        if caracter != " ":
            palabra_actual += caracter
        else:
            if palabra_actual != "":
                palabras.append(palabra_actual)
                palabra_actual = ""

    if palabra_actual != "":
        palabras.append(palabra_actual)

    return palabras


# Ejemplo:
texto = "esta es una frase cualquiera"
print(separar_palabras(texto))  # ['esta', 'es', 'una', 'frase', 'cualquiera']
```

### `join()` manual (unir palabras en un string)
```python
def unir_palabras(lista_palabras):
    if len(lista_palabras) == 0:
        return ""

    texto = lista_palabras[0]
    for i in range(1, len(lista_palabras)):
        texto += " " + lista_palabras[i]

    return texto
```

### Ordenamiento Burbuja (Bubble Sort) y conexión con Búsqueda Binaria
En los exámenes es frecuente el ejercicio integrado: **ordenar una lista a mano y luego buscar un elemento con búsqueda binaria**.

```python
def ordenar_burbuja(lista):
    n = len(lista)
    for i in range(n):
        for j in range(n - 1 - i):
            if lista[j] > lista[j + 1]:
                aux = lista[j]
                lista[j] = lista[j + 1]
                lista[j + 1] = aux
    return lista


# Integración con Búsqueda Binaria:
datos = [45, 12, 89, 23, 7, 56, 31]
buscado = 23

# Paso 1: Ordenar a mano
ordenar_burbuja(datos)
print("Lista ordenada:", datos)  # [7, 12, 23, 31, 45, 56, 89]

# Paso 2: Búsqueda binaria
posicion = busqueda_binaria(datos, buscado)
print(f"El elemento {buscado} está en el índice: {posicion}")
```
