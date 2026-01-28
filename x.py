"""
Sistema de Gestión de Biblioteca en Python
Proyecto educativo que demuestra:
- Arrays y listas para catálogo de libros
- Tuplas para información de libros
- Listas enlazadas para historial de préstamos
- Métodos: insert(), pop(), remove(), append(), sort(), clear()
- Algoritmos de ordenamiento (Bubble, Selection, Insertion)
- Búsqueda lineal y binaria
- Análisis de complejidad Big O
"""

import time
from datetime import datetime, timedelta


# CLASE PARA NODO DE LISTA ENLAZADA

class NodoPrestamo:
    """Nodo para lista enlazada - historial de préstamos"""
    def __init__(self, usuario, libro_id, titulo_libro):
        self.usuario = usuario
        self.libro_id = libro_id
        self.titulo_libro = titulo_libro
        self.fecha_prestamo = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.siguiente = None



# CLASE LISTA ENLAZADA PARA HISTORIAL

class HistorialPrestamos:
    """Lista enlazada para mantener historial de préstamos por usuario"""
    def __init__(self):
        self.cabeza = None
        self.total_prestamos = 0
    
    def agregar_prestamo(self, usuario, libro_id, titulo_libro):
        """
        Agrega un préstamo al inicio de la lista
        Complejidad: O(1) - inserción al inicio
        """
        nuevo_nodo = NodoPrestamo(usuario, libro_id, titulo_libro)
        nuevo_nodo.siguiente = self.cabeza
        self.cabeza = nuevo_nodo
        self.total_prestamos += 1
    
    def mostrar_historial_usuario(self, usuario, limite=10):
        """
        Muestra historial de préstamos de un usuario
        Complejidad: O(n) donde n = total de préstamos
        """
        print(f"\n📚 HISTORIAL DE PRÉSTAMOS - Usuario: {usuario}")
        print("=" * 70)
        
        actual = self.cabeza
        contador = 0
        encontrados = 0
        
        while actual and contador < limite:
            if actual.usuario.lower() == usuario.lower():
                print(f"{encontrados + 1}. [{actual.fecha_prestamo}]")
                print(f"   Libro: {actual.titulo_libro} (ID: {actual.libro_id})")
                print("-" * 70)
                encontrados += 1
            actual = actual.siguiente
            contador += 1
        
        if encontrados == 0:
            print(f"No hay préstamos registrados para {usuario}")
    
    def mostrar_todos_prestamos(self, limite=20):
        """
        Muestra todos los préstamos recientes
        Complejidad: O(n)
        """
        print("\n HISTORIAL COMPLETO DE PRÉSTAMOS")
        print("=" * 70)
        
        actual = self.cabeza
        contador = 0
        
        while actual and contador < limite:
            print(f"{contador + 1}. [{actual.fecha_prestamo}] Usuario: {actual.usuario}")
            print(f"   Libro: {actual.titulo_libro}")
            print("-" * 70)
            actual = actual.siguiente
            contador += 1
        
        if self.total_prestamos == 0:
            print("No hay préstamos registrados")



# CLASE PRINCIPAL: BIBLIOTECA

class Biblioteca:
    """Sistema completo de gestión de biblioteca"""
    
    def __init__(self):
        # Array/Lista principal de libros
        # Cada libro es una tupla: (id, titulo, autor, isbn, año, disponible, veces_prestado)
        self.catalogo = []
        self.siguiente_id = 1
        self.historial = HistorialPrestamos()
    
    
    # MÉTODOS BÁSICOS DE LISTA
    
    
    def append_libro(self, titulo, autor, isbn, año):
        """
        Método APPEND: Agrega libro al final del catálogo
        Complejidad: O(1) - operación amortizada
        """
        nuevo_libro = (self.siguiente_id, titulo, autor, isbn, año, True, 0)
        self.catalogo.append(nuevo_libro)  # append() agrega al final
        
        print(f" Libro agregado exitosamente con ID {self.siguiente_id}")
        print(f"   '{titulo}' por {autor}")
        self.siguiente_id += 1
    
    def insert_libro(self, posicion, titulo, autor, isbn, año):
        """
        Método INSERT: Inserta libro en posición específica
        Complejidad: O(n) - debe desplazar elementos
        """
        if posicion < 0 or posicion > len(self.catalogo):
            print(f" Posición inválida. Debe estar entre 0 y {len(self.catalogo)}")
            return
        
        nuevo_libro = (self.siguiente_id, titulo, autor, isbn, año, True, 0)
        self.catalogo.insert(posicion, nuevo_libro)  # insert() en posición específica
        
        print(f" Libro insertado en posición {posicion}")
        print(f"   '{titulo}' por {autor}")
        self.siguiente_id += 1
    
    def pop_libro(self, indice=None):
        """
        Método POP: Elimina y retorna libro
        - Sin argumento: elimina el último (O(1))
        - Con índice: elimina en posición específica (O(n))
        """
        if len(self.catalogo) == 0:
            print(" No hay libros en el catálogo para eliminar")
            return None
        
        if indice is None:
            libro_eliminado = self.catalogo.pop()  # pop() sin argumentos elimina el último
            print(f" Último libro eliminado del catálogo:")
            print(f"   '{libro_eliminado[1]}' por {libro_eliminado[2]}")
        else:
            if indice < 0 or indice >= len(self.catalogo):
                print(f" Índice inválido. Debe estar entre 0 y {len(self.catalogo) - 1}")
                return None
            libro_eliminado = self.catalogo.pop(indice)  # pop(indice) elimina en posición
            print(f" Libro eliminado de posición {indice}:")
            print(f"   '{libro_eliminado[1]}' por {libro_eliminado[2]}")
        
        return libro_eliminado
    
    def remove_libro_por_id(self, libro_id):
        """
        Método REMOVE: Elimina libro por ID
        Complejidad: O(n) - debe buscar y eliminar
        """
        for i, libro in enumerate(self.catalogo):
            if libro[0] == libro_id:
                libro_eliminado = self.catalogo.pop(i)
                print(f" Libro con ID {libro_id} eliminado:")
                print(f"   '{libro_eliminado[1]}' por {libro_eliminado[2]}")
                return
        
        print(f" No se encontró libro con ID {libro_id}")
    
    def clear_catalogo(self):
        """
        Método CLEAR: Elimina todos los libros del catálogo
        Complejidad: O(1)
        """
        cantidad = len(self.catalogo)
        self.catalogo.clear()  # clear() elimina todos los elementos
        print(f" Catálogo limpiado: {cantidad} libro(s) eliminado(s)")
    
    
    # ALGORITMOS DE ORDENAMIENTO
    
    
    def ordenar_por_titulo_builtin(self):
        """
        Ordena por título usando sort() de Python (Timsort)
        Complejidad: O(n log n)
        """
        inicio = time.time()
        
        # sort() ordena in-place, key especifica por qué campo ordenar
        self.catalogo.sort(key=lambda libro: libro[1].lower())  # Ordenar por título (índice 1)
        
        tiempo = time.time() - inicio
        print(f" Catálogo ordenado por título en {tiempo:.6f} segundos")
    
    def ordenar_por_autor_builtin(self):
        """
        Ordena por autor usando sort()
        Complejidad: O(n log n)
        """
        inicio = time.time()
        
        self.catalogo.sort(key=lambda libro: libro[2].lower())  # Ordenar por autor (índice 2)
        
        tiempo = time.time() - inicio
        print(f" Catálogo ordenado por autor en {tiempo:.6f} segundos")
    
    def ordenar_por_año_builtin(self):
        """
        Ordena por año usando sort()
        Complejidad: O(n log n)
        """
        inicio = time.time()
        
        self.catalogo.sort(key=lambda libro: libro[4], reverse=True)  # Ordenar por año (índice 4)
        
        tiempo = time.time() - inicio
        print(f" Catálogo ordenado por año en {tiempo:.6f} segundos")
    
    def bubble_sort_por_titulo(self):
        """
        Algoritmo BUBBLE SORT para ordenar por título
        Complejidad: O(n²)
        """
        inicio = time.time()
        n = len(self.catalogo)
        
        # Bubble Sort: compara elementos adyacentes
        for i in range(n):
            for j in range(0, n - i - 1):
                # Comparar títulos (índice 1)
                if self.catalogo[j][1].lower() > self.catalogo[j + 1][1].lower():
                    # Intercambiar
                    self.catalogo[j], self.catalogo[j + 1] = self.catalogo[j + 1], self.catalogo[j]
        
        tiempo = time.time() - inicio
        print(f" Bubble Sort completado en {tiempo:.6f} segundos")
    
    def selection_sort_por_autor(self):
        """
        Algoritmo SELECTION SORT para ordenar por autor
        Complejidad: O(n²)
        """
        inicio = time.time()
        n = len(self.catalogo)
        
        # Selection Sort: busca el mínimo y lo coloca al inicio
        for i in range(n):
            min_idx = i
            for j in range(i + 1, n):
                if self.catalogo[j][2].lower() < self.catalogo[min_idx][2].lower():
                    min_idx = j
            
            self.catalogo[i], self.catalogo[min_idx] = self.catalogo[min_idx], self.catalogo[i]
        
        tiempo = time.time() - inicio
        print(f" Selection Sort completado en {tiempo:.6f} segundos")
    
    def insertion_sort_por_año(self):
        """
        Algoritmo INSERTION SORT para ordenar por año
        Complejidad: O(n²) peor caso, O(n) mejor caso
        """
        inicio = time.time()
        
        # Insertion Sort: inserta cada elemento en su posición correcta
        for i in range(1, len(self.catalogo)):
            libro_actual = self.catalogo[i]
            j = i - 1
            
            # Mover elementos menores hacia adelante
            while j >= 0 and self.catalogo[j][4] < libro_actual[4]:
                self.catalogo[j + 1] = self.catalogo[j]
                j -= 1
            
            self.catalogo[j + 1] = libro_actual
        
        tiempo = time.time() - inicio
        print(f" Insertion Sort completado en {tiempo:.6f} segundos")
    
    
    # BÚSQUEDA LINEAL
    # 
    
    def busqueda_lineal_por_id(self, libro_id):
        """
        Búsqueda lineal por ID
        Complejidad: O(n) - debe recorrer toda la lista en el peor caso
        """
        inicio = time.time()
        
        for libro in self.catalogo:
            if libro[0] == libro_id:
                tiempo = time.time() - inicio
                print(f"\n Libro encontrado en {tiempo:.6f} segundos (búsqueda lineal)")
                return libro
        
        tiempo = time.time() - inicio
        print(f"\n Libro no encontrado (búsqueda lineal - {tiempo:.6f} segundos)")
        return None
    
    def busqueda_lineal_por_titulo(self, titulo):
        """
        Búsqueda lineal por título (coincidencia parcial)
        Complejidad: O(n)
        """
        inicio = time.time()
        resultados = []
        
        for libro in self.catalogo:
            if titulo.lower() in libro[1].lower():
                resultados.append(libro)
        
        tiempo = time.time() - inicio
        
        if len(resultados) > 0:
            print(f"\n Se encontraron {len(resultados)} libro(s) en {tiempo:.6f} segundos")
            return resultados
        else:
            print(f"\n No se encontraron libros con '{titulo}' ({tiempo:.6f} segundos)")
            return []
    
    
    # BÚSQUEDA BINARIA
    
    
    def busqueda_binaria_por_id(self, libro_id):
        """
        Búsqueda binaria por ID (requiere catálogo ordenado por ID)
        Complejidad: O(log n) - mucho más rápido que búsqueda lineal
        """
        # Primero ordenar por ID
        self.catalogo.sort(key=lambda libro: libro[0])
        
        inicio = time.time()
        izquierda = 0
        derecha = len(self.catalogo) - 1
        
        while izquierda <= derecha:
            medio = (izquierda + derecha) // 2
            libro_medio = self.catalogo[medio]
            
            if libro_medio[0] == libro_id:
                tiempo = time.time() - inicio
                print(f"\n Libro encontrado en {tiempo:.6f} segundos (búsqueda binaria)")
                return libro_medio
            elif libro_medio[0] < libro_id:
                izquierda = medio + 1
            else:
                derecha = medio - 1
        
        tiempo = time.time() - inicio
        print(f"\n Libro no encontrado (búsqueda binaria - {tiempo:.6f} segundos)")
        return None
    
    
    # GESTIÓN DE PRÉSTAMOS
    
    
    def prestar_libro(self, libro_id, usuario):
        """
        Presta un libro a un usuario
        Complejidad: O(n) - búsqueda + actualización
        """
        for i, libro in enumerate(self.catalogo):
            if libro[0] == libro_id:
                if libro[5]:  # Si está disponible (índice 5)
                    # Crear nueva tupla con disponibilidad actualizada
                    libro_actualizado = (
                        libro[0], libro[1], libro[2], libro[3], libro[4],
                        False,  # Ya no disponible
                        libro[6] + 1  # Incrementar contador de préstamos
                    )
                    self.catalogo[i] = libro_actualizado
                    
                    # Agregar al historial (O(1))
                    self.historial.agregar_prestamo(usuario, libro_id, libro[1])
                    
                    print(f"\n Libro prestado exitosamente a {usuario}")
                    print(f"   '{libro[1]}' por {libro[2]}")
                    return True
                else:
                    print(f"\n El libro '{libro[1]}' no está disponible")
                    return False
        
        print(f"\n No se encontró libro con ID {libro_id}")
        return False
    
    def devolver_libro(self, libro_id):
        """
        Marca un libro como devuelto
        Complejidad: O(n)
        """
        for i, libro in enumerate(self.catalogo):
            if libro[0] == libro_id:
                if not libro[5]:  # Si NO está disponible
                    # Crear nueva tupla con disponibilidad actualizada
                    libro_actualizado = (
                        libro[0], libro[1], libro[2], libro[3], libro[4],
                        True,  # Ahora disponible
                        libro[6]  # Mantener contador de préstamos
                    )
                    self.catalogo[i] = libro_actualizado
                    
                    print(f"\n Libro devuelto exitosamente")
                    print(f"   '{libro[1]}' por {libro[2]}")
                    return True
                else:
                    print(f"\n El libro '{libro[1]}' ya está disponible")
                    return False
        
        print(f"\n No se encontró libro con ID {libro_id}")
        return False
    
    
    # FILTROS Y CONSULTAS
    
    
    def filtrar_disponibles(self):
        """
        Filtra libros disponibles
        Complejidad: O(n)
        """
        disponibles = [libro for libro in self.catalogo if libro[5]]
        return disponibles
    
    def filtrar_prestados(self):
        """
        Filtra libros prestados
        Complejidad: O(n)
        """
        prestados = [libro for libro in self.catalogo if not libro[5]]
        return prestados
    
    def libros_por_autor(self, autor):
        """
        Filtra libros de un autor específico
        Complejidad: O(n)
        """
        libros = [libro for libro in self.catalogo if autor.lower() in libro[2].lower()]
        return libros
    
    def libros_mas_prestados(self, top=5):
        """
        Retorna los libros más prestados
        Complejidad: O(n log n) por el ordenamiento
        """
        libros_ordenados = sorted(self.catalogo, key=lambda libro: libro[6], reverse=True)
        return libros_ordenados[:top]
    
    
    # VISUALIZACIÓN
    
    
    def mostrar_catalogo(self):
        """Muestra todos los libros del catálogo"""
        print("\n CATÁLOGO DE BIBLIOTECA")
        print("=" * 90)
        
        if len(self.catalogo) == 0:
            print("El catálogo está vacío")
            return
        
        for i, libro in enumerate(self.catalogo):
            libro_id, titulo, autor, isbn, año, disponible, veces_prestado = libro
            estado = " Disponible" if disponible else " Prestado"
            
            print(f"\n{i}. [ID: {libro_id}] {titulo}")
            print(f"   Autor: {autor} | Año: {año} | ISBN: {isbn}")
            print(f"   Estado: {estado} | Préstamos: {veces_prestado}")
            print("-" * 90)
    
    def mostrar_estadisticas(self):
        """Muestra estadísticas de la biblioteca"""
        print("\n ESTADÍSTICAS DE LA BIBLIOTECA")
        print("=" * 60)
        
        total = len(self.catalogo)
        disponibles = len([l for l in self.catalogo if l[5]])
        prestados = total - disponibles
        
        print(f"Total de libros: {total}")
        print(f"Disponibles: {disponibles}")
        print(f"Prestados: {prestados}")
        
        if total > 0:
            total_prestamos = sum([l[6] for l in self.catalogo])
            promedio = total_prestamos / total
            print(f"Total de préstamos históricos: {total_prestamos}")
            print(f"Promedio de préstamos por libro: {promedio:.2f}")
            
            # Libro más prestado
            mas_prestado = max(self.catalogo, key=lambda l: l[6])
            print(f"\n🏆 Libro más prestado:")
            print(f"   '{mas_prestado[1]}' - {mas_prestado[6]} préstamos")
    
    def analisis_complejidad(self):
        """Muestra análisis de complejidad Big O de cada operación"""
        print("\n🔍 ANÁLISIS DE COMPLEJIDAD BIG O")
        print("=" * 75)
        print("Operación                              | Complejidad | Explicación")
        print("-" * 75)
        print("append()                               | O(1)        | Agregar al final")
        print("insert(posición)                       | O(n)        | Desplazar elementos")
        print("pop() sin índice                       | O(1)        | Eliminar último")
        print("pop(índice)                            | O(n)        | Desplazar elementos")
        print("remove()                               | O(n)        | Buscar y eliminar")
        print("clear()                                | O(1)        | Vaciar lista")
        print("sort() - Timsort                       | O(n log n)  | Ordenamiento óptimo")
        print("Bubble Sort                            | O(n²)       | Bucles anidados")
        print("Selection Sort                         | O(n²)       | Búsqueda del mínimo")
        print("Insertion Sort                         | O(n²)       | Inserción ordenada")
        print("Búsqueda lineal                        | O(n)        | Revisar cada elemento")
        print("Búsqueda binaria                       | O(log n)    | Dividir a la mitad")
        print("Prestar/Devolver libro                 | O(n)        | Buscar + actualizar")
        print("Filtrar por criterio                   | O(n)        | Revisar todos")
        print("Historial (lista enlazada - agregar)   | O(1)        | Insertar al inicio")



# DATOS DE EJEMPLO

def cargar_libros_ejemplo(biblioteca):
    
    libros = [
        ("Cien años de soledad", "Gabriel García Márquez", "978-0307474728", 1967),
        ("Don Quijote de la Mancha", "Miguel de Cervantes", "978-8424936426", 1605),
        ("1984", "George Orwell", "978-0451524935", 1949),
        ("El principito", "Antoine de Saint-Exupéry", "978-0156012195", 1943),
        ("Crimen y castigo", "Fiódor Dostoyevski", "978-0486415871", 1866),
        ("Orgullo y prejuicio", "Jane Austen", "978-0141439518", 1813),
        ("Rayuela", "Julio Cortázar", "978-8420411415", 1963),
        ("El amor en los tiempos del cólera", "Gabriel García Márquez", "978-0307389732", 1985),
        ("La sombra del viento", "Carlos Ruiz Zafón", "978-0143034902", 2001),
        ("Los detectives salvajes", "Roberto Bolaño", "978-0312427481", 1998),
    ]
    
    for titulo, autor, isbn, año in libros:
        biblioteca.append_libro(titulo, autor, isbn, año)



# MENÚ PRINCIPAL

def menu_principal():
    """Menú interactivo del sistema de biblioteca"""
    biblioteca = Biblioteca()
    
    # Cargar libros de ejemplo
    print(" Cargando catálogo inicial...")
    cargar_libros_ejemplo(biblioteca)
    print(" Catálogo cargado con éxito\n")
    
    while True:
        print("\n" + "=" * 75)
        print(" SISTEMA DE GESTIÓN DE BIBLIOTECA - MENÚ PRINCIPAL")
        print("=" * 75)
        print("\n--- GESTIÓN DE LIBROS ---")
        print("1.  Agregar libro al catálogo (append)")
        print("2.  Insertar libro en posición (insert)")
        print("3.  Eliminar último libro (pop)")
        print("4.  Eliminar libro por índice (pop con índice)")
        print("5.  Eliminar libro por ID (remove)")
        print("6.  Limpiar catálogo completo (clear)")
        print("\n--- BÚSQUEDA ---")
        print("7.  Buscar libro por ID (búsqueda lineal)")
        print("8.  Buscar libro por ID (búsqueda binaria)")
        print("9.  Buscar libros por título")
        print("10. Buscar libros por autor")
        print("\n--- ORDENAMIENTO ---")
        print("11. Ordenar por título (sort)")
        print("12. Ordenar por autor (sort)")
        print("13. Ordenar por año (sort)")
        print("14. Ordenar por título (Bubble Sort)")
        print("15. Ordenar por autor (Selection Sort)")
        print("16. Ordenar por año (Insertion Sort)")
        print("\n--- PRÉSTAMOS ---")
        print("17. Prestar libro")
        print("18. Devolver libro")
        print("19. Ver libros disponibles")
        print("20. Ver libros prestados")
        print("21. Ver historial de préstamos por usuario")
        print("22. Ver historial completo de préstamos")
        print("\n--- REPORTES ---")
        print("23. Mostrar catálogo completo")
        print("24. Ver estadísticas")
        print("25. Libros más prestados (TOP 5)")
        print("26. Ver análisis de complejidad Big O")
        print("\n0.  Salir")
        print("=" * 75)
        
        opcion = input("\n👉 Selecciona una opción: ")
        
        if opcion == "1":
            titulo = input("Título: ")
            autor = input("Autor: ")
            isbn = input("ISBN: ")
            año = int(input("Año de publicación: "))
            biblioteca.append_libro(titulo, autor, isbn, año)
        
        elif opcion == "2":
            pos = int(input("Posición donde insertar: "))
            titulo = input("Título: ")
            autor = input("Autor: ")
            isbn = input("ISBN: ")
            año = int(input("Año de publicación: "))
            biblioteca.insert_libro(pos, titulo, autor, isbn, año)
        
        elif opcion == "3":
            biblioteca.pop_libro()
        
        elif opcion == "4":
            idx = int(input("Índice a eliminar: "))
            biblioteca.pop_libro(idx)
        
        elif opcion == "5":
            libro_id = int(input("ID de libro a eliminar: "))
            biblioteca.remove_libro_por_id(libro_id)
        
        elif opcion == "6":
            confirmacion = input("¿Estás seguro de limpiar TODO el catálogo? (s/n): ")
            if confirmacion.lower() == 's':
                biblioteca.clear_catalogo()
        
        elif opcion == "7":
            libro_id = int(input("ID de libro a buscar: "))
            libro = biblioteca.busqueda_lineal_por_id(libro_id)
            if libro:
                print(f"\n {libro[1]}")
                print(f"   Autor: {libro[2]} | Año: {libro[4]}")
        
        elif opcion == "8":
            libro_id = int(input("ID de libro a buscar: "))
            libro = biblioteca.busqueda_binaria_por_id(libro_id)
            if libro:
                print(f"\n {libro[1]}")
                print(f"   Autor: {libro[2]} | Año: {libro[4]}")
        
        elif opcion == "9":
            titulo = input("Título a buscar (puede ser parcial): ")
            resultados = biblioteca.busqueda_lineal_por_titulo(titulo)
            for libro in resultados:
                print(f"   [ID: {libro[0]}] {libro[1]} - {libro[2]}")
        
        elif opcion == "10":
            autor = input("Autor a buscar: ")
            resultados = biblioteca.libros_por_autor(autor)
            print(f"\n Libros de {autor}:")
            for libro in resultados:
                print(f"   [ID: {libro[0]}] {libro[1]}")
        
        elif opcion == "11":
            biblioteca.ordenar_por_titulo_builtin()
        
        elif opcion == "12":
            biblioteca.ordenar_por_autor_builtin()
        
        elif opcion == "13":
            biblioteca.ordenar_por_año_builtin()
        
        elif opcion == "14":
            biblioteca.bubble_sort_por_titulo()
        
        elif opcion == "15":
            biblioteca.selection_sort_por_autor()
        
        elif opcion == "16":
            biblioteca.insertion_sort_por_año()
        
        elif opcion == "17":
            libro_id = int(input("ID del libro a prestar: "))
            usuario = input("Nombre del usuario: ")
            biblioteca.prestar_libro(libro_id, usuario)
        
        elif opcion == "18":
            libro_id = int(input("ID del libro a devolver: "))
            biblioteca.devolver_libro(libro_id)
        
        elif opcion == "19":
            disponibles = biblioteca.filtrar_disponibles()
            print(f"\n LIBROS DISPONIBLES ({len(disponibles)}):")
            for libro in disponibles:
                print(f"   [ID: {libro[0]}] {libro[1]} - {libro[2]}")
        
        elif opcion == "20":
            prestados = biblioteca.filtrar_prestados()
            print(f"\n LIBROS PRESTADOS ({len(prestados)}):")
            for libro in prestados:
                print(f"   [ID: {libro[0]}] {libro[1]} - {libro[2]}")
        
        elif opcion == "21":
            usuario = input("Nombre del usuario: ")
            biblioteca.historial.mostrar_historial_usuario(usuario)
        
        elif opcion == "22":
            biblioteca.historial.mostrar_todos_prestamos()
        
        elif opcion == "23":
            biblioteca.mostrar_catalogo()
        
        elif opcion == "24":
            biblioteca.mostrar_estadisticas()
        
        elif opcion == "25":
            top = biblioteca.libros_mas_prestados(5)
            print("\n🏆 TOP 5 LIBROS MÁS PRESTADOS:")
            for i, libro in enumerate(top, 1):
                print(f"{i}. {libro[1]} - {libro[6]} préstamos")
        
        elif opcion == "26":
            biblioteca.analisis_complejidad()
        
        elif opcion == "0":
            print("\n ¡Gracias por usar el sistema de biblioteca! ")
            break
        
        else:
            print(" Opción inválida")
        
        input("\nPresiona Enter para continuar...")



# EJECUTAR PROGRAMA
if __name__ == "__main__":
    menu_principal()