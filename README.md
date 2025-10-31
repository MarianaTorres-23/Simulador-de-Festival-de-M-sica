Crea un programa en Python que simule un festival musical en el que participen distintos tipos de artistas.
El programa debe hacer uso de herencia, polimorfismo y constructores.

1️⃣ Clase base: Artista
Atributos:

nombre

genero

popularidad (entero del 1 al 100)

Métodos:

presentarse(): imprime un mensaje genérico de presentación.

actuar(): método que será sobrescrito por las subclases.

despedirse(): imprime un mensaje de despedida.

2️⃣ Subclases de Artista:
🎤 Clase Cantante
Atributo adicional:

cancion_mas_popular

Sobrescribe el método actuar() para mostrar:

“🎶 [nombre] canta su éxito [cancion_mas_popular] con gran energía.”

🎧 Clase DJ
Atributo adicional:

estilo

Sobrescribe el método actuar() para mostrar:

“🎧 El DJ [nombre] mezcla temas de estilo [estilo], haciendo vibrar al público.”

🎸 Clase Banda
Atributo adicional:

integrantes (número de integrantes)

Sobrescribe el método actuar() para mostrar:

“🎸 La banda [nombre] con [integrantes] integrantes toca un poderoso solo de guitarra.”

3️⃣ Crea una función iniciar_festival(lista_artistas)
Esta función:

Recibe una lista de artistas.

Llama a presentarse(), actuar() y despedirse() de cada uno.

Muestra una separación entre presentaciones (por ejemplo, “🎆 Fin de la actuación 🎆”).

Este proceso debe usar polimorfismo, sin condicionales para distinguir el tipo de artista.

4️⃣ En el programa principal (main.py)
Pregunta cuántos artistas se presentarán.

Por cada uno, solicita:

Tipo de artista (Cantante, DJ o Banda)

Nombre

Género musical

Popularidad

Y su atributo específico según el tipo

Crea los objetos correspondientes y agrégalos a una lista.

Llama a iniciar_festival(lista_artistas).
