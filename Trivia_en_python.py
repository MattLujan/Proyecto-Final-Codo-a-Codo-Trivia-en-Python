# HISTORIA:
preguntas_historia = ["\n¿En qué año se formó el primer gobierno patrio?", "\n¿En qué año se realizó el cruce de los Andes?", "\n¿Quién fue el militar que realizó la campaña del Desierto?"]

opciones_historia = ["\na) 1820\nb) 1853\nc) 1810\nd) 1900\n", "\na) 1825\nb) 1817\nc) 1889\nd) 1815\n", "\na) Bartolomé Mitre\nb) Julio Argentino Roca\nc) Domingo Faustino Sarmiento\nd) Juan Domingo Perón"]

respuestas_historia = ["c", "b", "b"]

# ARTE:
preguntas_arte = ["\n¿Quién pintó la Mona Lisa?", "\n¿Quién fue el que diseñó el templo de 'La sagrada Familia' de Barcelona, España ?", "\n¿Cómo se llama el pintor que se cortó la oreja?"]

opciones_arte = ["\na) Salvador Dali\nb) Miguel Angel\nc) Andy warhol\nd) Leonardo Da Vinci\n", "\na) Michelangelo Buonarroti \nb) Antemio de Tralles \nc) Frank Lloyd Wright \nd) Antoni Gaudí\n", "\na) Henri de Toulouse-Lautrec \nb) Paul Cézanne \nc) Vincent van Gogh \nd) Salvador Dalí"]

respuestas_arte = ["d", "d", "c"]

# DEPORTES:
preguntas_deportes = ["\n¿En cuántas copas del mundo participó la selección Argentina de fútbol?", "\n¿Qué medalla obtuvieron Las Leonas en el Mundial de Hockey femenino 2022?", "\n¿Cada cuántos años se celebran los Juegos Olímpicos?"]

opciones_deportes = ["\na) 10\nb) 5\nc) 22\nd) 18\n", "\na) Oro\nb) Plata\nc) Bronce\nd) No participaron\n", "\na) 3\nb) 4\nc) 2\nd) 5"]

respuestas_deportes = ["d", "b", "b"]

# MÚSICA:
preguntas_musica = ["\n¿Quién compuso la famosa canción 'Solo le pido a Dios'?", "¿Cuál es el nombre del galardón a la musica nacional?", "\n¿Cuál es el disco de rock Argentino más vendido de todos los tiempos?"]

opciones_musica = ["\na) León Gieco\nb) Mercedes Sosa\nc) Charly Garcia\nd) Fito Paez", "\na) Premios ACE \nb) Premios Martín Fierro\nc) Premios Gardel\nd) Premios Cóndor de Plata\n", "\na) El amor después del amor(FITO PÁEZ) \nb) Canción Animal(SODA STEREO) \nc) Rockas Vivas(ZAS) \nd) Alta Suciedad(ANDRES CALAMARO)"]

respuestas_musica = ["a", "c", "a"]

# LITERATURA:
preguntas_literatura = ["\n¿Quién escribió el Martín Fierro?", "\n¿Cuál es la nacionalidad de Pablo Neruda?", "\n¿Cuál es el libro más vendido de la historia?"]

opciones_literatura = ["\na) José Hernández\nb) Julio Cortázar\nc) Alfonsina Storni\nd) Jorge Luis Borges\n", "\na) Chileno\nb) Argentino\nc) Colombiano\nd) Mexicano\n", "\na) El Corán\nb) La Biblia\nc) El Quijote de la Mancha\nd) La saga de Harry Potter"]

respuestas_literatura = ["a", "a", "b"]

    # COMIENZO DE LA TRIVIA:
nombre_jugador = input("Bienvenido/a a la Super Trivia. ¿Cúal es tu nombre? ")
profesion_jugador = input("Muy bien " + nombre_jugador + ", ¿A qué te dedicas? ")
puntaje_jugador = 0
print("\nNOMBRE DEL JUGADOR 1:", nombre_jugador, "\nPROFESIÓN:", profesion_jugador, "\nPUNTAJE:", puntaje_jugador)

print("\nLa Super Trivia está compuesta de 5 categorías: " + "\n(1)- HISTORIA ARGENTINA\n(2)- ARTE\n(3)- DEPORTES\n(4)- MÚSICA\n(5)- LITERATURA.\nPor cada respuesta correcta, obtienes un punto.")

    # PRIMERA PREGUNTA HISTORIA:
print("\nEmpezamos con la categoría: HISTORIA ARGENTINA. Primera pregunta:")
print(preguntas_historia[0])
print(opciones_historia[0])
    
def pregunta1_historia():
    respuesta1_historia = input("Elije la opción correcta: ")
    return respuesta1_historia
respuesta1_historia = pregunta1_historia()

while respuesta1_historia not in ["a", "b", "c", "d"]:
        respuesta1_historia = input("Opción inválida. Por favor, elige una opción válida: ")

if respuesta1_historia == respuestas_historia[0]:
        puntaje_jugador += 1
        print("¡Respuesta correcta! \nPUNTAJE:", puntaje_jugador)   
else:
        print("Respuesta incorrecta. La respuesta correcta era la c, 1810")
    
    # SEGUNDA PREGUNTA DE HISTORIA:
print("\nVamos con la segunda pregunta:")
print(preguntas_historia[1])
print(opciones_historia[1])

def pregunta2_historia():
        respuesta2_historia = input("Elije la opción correcta: ")
        return respuesta2_historia
respuesta2_historia = pregunta2_historia()

while respuesta2_historia not in ["a", "b", "c", "d"]:
        respuesta2_historia = input("Opción inválida. Por favor, elige una opción válida: ")
    
if respuesta2_historia == respuestas_historia[1]:
        puntaje_jugador += 1
        print("¡Respuesta correcta! \nPUNTAJE:", puntaje_jugador)
else:
        print("Respuesta incorrecta. La respuesta correcta era la b, 1817")
    
    # TERCERA PREGUNTA DE HISTORIA:
print("\nVamos con la tercera pregunta:")
print(preguntas_historia[2])
print(opciones_historia[2])

def pregunta3_historia():
    respuesta3_historia = input("\nElije la opción correcta: ")
    return respuesta3_historia
respuesta3_historia = pregunta3_historia()

while respuesta3_historia not in ["a", "b", "c", "d"]:
    respuesta3_historia = input("Opción inválida. Por favor, elige una opción válida: ")

if respuesta3_historia == respuestas_historia[2]:
        puntaje_jugador += 1
        print("¡Respuesta correcta! \nPUNTAJE:", puntaje_jugador)
else:
        print("Respuesta incorrecta. La respuesta correcta era la b, Julio Argentino Roca")

    # PREGUNTA SI QUIERE SEGUIR JUGANDO:
print("\nHasta el momento tienes PUNTAJE:", puntaje_jugador)
seguir_jugando = input("\n¿Deseas seguir jugando a la trivia?(S/N): ")
if seguir_jugando.upper() != "S":
    print("FIN DEL JUEGO. GRACIAS POR PARTICIPAR")       
else:
    print("¡Continuemos con la trivia! Vamos con la siguiente categoría, ARTE.")

        # PRIMERA PREGUNTA ARTE:
    print(preguntas_arte[0])
    print(opciones_arte[0])

    def pregunta1_arte():
        respuesta1_arte = input("Elije la opción correcta: ")
        return respuesta1_arte
    respuesta1_arte = pregunta1_arte()

    while respuesta1_arte not in ["a", "b", "c", "d"]:
        respuesta1_arte = input("Opción inválida. Por favor, elige una opción válida: ")

    if respuesta1_arte == respuestas_arte[0]:
        puntaje_jugador += 1
        print("¡Respuesta correcta! \nPUNTAJE:", puntaje_jugador)
    else:
        print("Respuesta incorrecta. La respuesta correcta era la d, Leonardo Da Vinci")

        # SEGUNDA PREGUNTA DE ARTE:
    print("\nVamos con la segunda pregunta:")
    print(preguntas_arte[1])
    print(opciones_arte[1])

    def pregunta2_arte():
        respuesta2_arte = input("Elije la opción correcta: ")
        return respuesta2_arte
    respuesta2_arte = pregunta2_arte()

    while respuesta2_arte not in ["a", "b", "c", "d"]:
        respuesta2_arte = input("Opción inválida. Por favor, elige una opción válida: ")

    if respuesta2_arte == respuestas_arte[1]:
        puntaje_jugador += 1
        print("¡Respuesta correcta! \nPUNTAJE:", puntaje_jugador)
    else:
        print("Respuesta incorrecta. La respuesta correcta era la d, Antoni Gaudí")

    # TERCERA PREGUNTA DE ARTE:
    print("\nVamos con la tercera pregunta:")
    print(preguntas_arte[2])
    print(opciones_arte[2])

    def pregunta3_arte():
        respuesta3_arte = input("\nElije la opción correcta: ")
        return respuesta3_arte
    respuesta3_arte = pregunta3_arte()

    while respuesta3_arte not in ["a", "b", "c", "d"]:
        respuesta3_arte = input("Opción inválida. Por favor, elige una opción válida: ")

    if respuesta3_arte == respuestas_arte[2]:
        puntaje_jugador += 1
        print("¡Respuesta correcta! \nPUNTAJE:", puntaje_jugador)
    else:
        print("Respuesta incorrecta. La respuesta correcta era la c, Vincent van Gogh")


# PREGUNTA SI QUIERE SEGUIR JUGANDO:
    print("\nHasta el momento tienes PUNTAJE:", puntaje_jugador)
    seguir_jugando = input("\n¿Deseas seguir jugando a la trivia?(S/N): ")
    if seguir_jugando.upper() != "S":
        print("FIN DEL JUEGO. GRACIAS POR PARTICIPAR")
    else:
        print("¡Continuemos con la trivia! Vamos con la siguiente categoría, DEPORTES.")

        # PRIMERA PREGUNTA DEPORTES:
        print(preguntas_deportes[0])
        print(opciones_deportes[0])

        def pregunta1_deportes():
            respuesta1_deportes = input("Elije la opción correcta: ")
            return respuesta1_deportes
        respuesta1_deportes = pregunta1_deportes()

        while respuesta1_deportes not in ["a", "b", "c", "d"]:
            respuesta1_deportes = input("Opción inválida. Por favor, elige una opción válida: ")

        if respuesta1_deportes == respuestas_deportes[0]:
            puntaje_jugador += 1
            print("¡Respuesta correcta! \nPUNTAJE:", puntaje_jugador)
        else:
            print("Respuesta incorrecta. La respuesta correcta era la d, 18")

        # SEGUNDA PREGUNTA DE DEPORTES:
        print("\nVamos con la segunda pregunta:")
        print(preguntas_deportes[1])
        print(opciones_deportes[1])

        def pregunta2_deportes():
            respuesta2_deportes = input("Elije la opción correcta: ")
            return respuesta2_deportes
        respuesta2_deportes = pregunta2_deportes()

        while respuesta2_deportes not in ["a", "b", "c", "d"]:
            respuesta2_deportes = input("Opción inválida. Por favor, elige una opción válida: ")

        if respuesta2_deportes == respuestas_deportes[1]:
            puntaje_jugador += 1
            print("¡Respuesta correcta! \nPUNTAJE:", puntaje_jugador)
        else:
            print("Respuesta incorrecta. La respuesta correcta era la b, Plata")

    # TERCERA PREGUNTA DE DEPORTES:
        print("\nVamos con la tercera pregunta:")
        print(preguntas_deportes[2])
        print(opciones_deportes[2])

        def pregunta3_deportes():
            respuesta3_deportes = input("\nElije la opción correcta: ")
            return respuesta3_deportes
        respuesta3_deportes = pregunta3_deportes()

        while respuesta3_deportes not in ["a", "b", "c", "d"]:
            respuesta3_deportes = input("Opción inválida. Por favor, elige una opción válida: ")

        if respuesta3_deportes == respuestas_deportes[2]:
            puntaje_jugador += 1
            print("¡Respuesta correcta! \nPUNTAJE:", puntaje_jugador)
        else:
            print("Respuesta incorrecta. La respuesta correcta era la b, 4")


# PREGUNTA SI QUIERE SEGUIR JUGANDO:
        print("\nHasta el momento tienes PUNTAJE:", puntaje_jugador)
        seguir_jugando = input("\n¿Deseas seguir jugando a la trivia?(S/N): ")
        if seguir_jugando.upper() != "S":
            print("FIN DEL JUEGO. GRACIAS POR PARTICIPAR")
        else:
            print("¡Continuemos con la trivia! Vamos con la siguiente categoría, MÚSICA.")
        
            # PRIMERA PREGUNTA MÚSICA:
            print(preguntas_musica[0])
            print(opciones_musica[0])

            def pregunta1_musica():
                respuesta1_musica = input("\nElije la opción correcta: ")
                return respuesta1_musica
            respuesta1_musica = pregunta1_musica()

            while respuesta1_musica not in ["a", "b", "c", "d"]:
                respuesta1_musica = input("Opción inválida. Por favor, elige una opción válida: ")

            if respuesta1_musica == respuestas_musica[0]:
                puntaje_jugador += 1
                print("¡Respuesta correcta! \nPUNTAJE:", puntaje_jugador)
            else:
                print("Respuesta incorrecta. La respuesta correcta era la a, León Gieco")

            # SEGUNDA PREGUNTA DE MÚSICA:
            print("\nVamos con la segunda pregunta:")
            print(preguntas_musica[1])
            print(opciones_musica[1])

            def pregunta2_musica():
                respuesta2_musica = input("Elije la opción correcta: ")
                return respuesta2_musica
            respuesta2_musica = pregunta2_musica()

            while respuesta2_musica not in ["a", "b", "c", "d"]:
                respuesta2_musica = input("Opción inválida. Por favor, elige una opción válida: ")

            if respuesta2_musica == respuestas_musica[1]:
                puntaje_jugador += 1
                print("¡Respuesta correcta! \nPUNTAJE:", puntaje_jugador)
            else:
                print("Respuesta incorrecta. La respuesta correcta era la c, Premios Gardel")

            # TERCERA PREGUNTA DE MÚSICA:
            print("\nVamos con la tercera pregunta:")
            print(preguntas_musica[2])
            print(opciones_musica[2])

            def pregunta3_musica():
                respuesta3_musica = input("\nElije la opción correcta: ")
                return respuesta3_musica
            respuesta3_musica = pregunta3_musica()

            while respuesta3_musica not in ["a", "b", "c", "d"]:
                respuesta3_musica = input("Opción inválida. Por favor, elige una opción válida: ")

            if respuesta3_musica == respuestas_musica[2]:
                puntaje_jugador += 1
                print("¡Respuesta correcta! \nPUNTAJE:", puntaje_jugador)
            else:
                print("Respuesta incorrecta. La respuesta correcta era la a, El amor después del amor(FITO PÁEZ)")


# PREGUNTA SI QUIERE SEGUIR JUGANDO:
            print("\nHasta el momento tienes PUNTAJE:", puntaje_jugador)
            seguir_jugando = input("\n¿Deseas seguir jugando a la trivia?(S/N): ")
            if seguir_jugando.upper() != "S":
                print("FIN DEL JUEGO. GRACIAS POR PARTICIPAR")
            else:
                print("¡Continuemos con la trivia! Vamos con la Última Categoría, LITERATURA.")

        # PRIMERA PREGUNTA LITERATURA:
                print(preguntas_literatura[0])
                print(opciones_literatura[0])

                def pregunta1_literatura():
                    respuesta1_literatura = input("Elije la opción correcta: ")
                    return respuesta1_literatura
                respuesta1_literatura = pregunta1_literatura()

                while respuesta1_literatura not in ["a", "b", "c", "d"]:
                    respuesta1_literatura = input("Opción inválida. Por favor, elige una opción válida: ")

                if respuesta1_literatura == respuestas_literatura[0]:
                    puntaje_jugador += 1
                    print("¡Respuesta correcta! \nPUNTAJE:", puntaje_jugador)
                else:
                    print("Respuesta incorrecta. La respuesta correcta era la a, José Hernández")

        # SEGUNDA PREGUNTA DE LITERATURA:
                print("\nVamos con la segunda pregunta:")
                print(preguntas_literatura[1])
                print(opciones_literatura[1])

                def pregunta2_literatura():
                    respuesta2_literatura = input("Elije la opción correcta: ")
                    return respuesta2_literatura
                respuesta2_literatura = pregunta2_literatura()

                while respuesta2_literatura not in ["a", "b", "c", "d"]:
                    respuesta2_literatura = input("Opción inválida. Por favor, elige una opción válida: ")

                if respuesta2_literatura == respuestas_literatura[1]:
                    puntaje_jugador += 1
                    print("¡Respuesta correcta! \nPUNTAJE:", puntaje_jugador)
                else:
                    print("Respuesta incorrecta. La respuesta correcta era la a, Chileno")

        # TERCERA PREGUNTA DE LITERATURA:
                print("\nVamos con la tercera pregunta:")
                print(preguntas_literatura[2])
                print(opciones_literatura[2])

                def pregunta3_literatura():
                    respuesta3_literatura = input("\nElije la opción correcta: ")
                    return respuesta3_literatura
                respuesta3_literatura = pregunta3_literatura()

                while respuesta3_literatura not in ["a", "b", "c", "d"]:
                    respuesta3_literatura = input("Opción inválida. Por favor, elige una opción válida: ")

                if respuesta3_literatura == respuestas_literatura[2]:
                    puntaje_jugador += 1
                    print("¡Respuesta correcta! \nPUNTAJE:", puntaje_jugador)
                else:
                    print("Respuesta incorrecta. La respuesta correcta era la b, La Biblia")

                print("\nLlegamos al Final de la Trivia. \nPUNTAJE FINAL:", puntaje_jugador, "Gracias por participar!!!")


