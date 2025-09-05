#ejercicio 1 de tarea: problema de la antorcha


#mi lógica dice que primero siempre de todo el array de inicio 
#se elijan los menores y siempre serán los 2 que van juntos 
#se tiene que considerar los casos extremos, caso = 1 (se va solo )
#caso = 2 (son los unicos entonces van juntos)
#caso = 3 (se van los 2 menores, regresa el más pequeño de ambos por
#el sobrante)
#caso = 4 (se van 2 menores, regresa el más pequeño, se van 2 mayores
#se regresa el menor de la meta para llevarse al pequeño)
#caso = 5 (se van 2 menores, regresa el más pequeño, se van 2 mayores
#regresa el más pequeño de la meta y se van )

import sys

def pasar_puente(*args):
    inicio = list(args) # definimos los elementos que se encuentran en el inicio
    tiempo = 0
    puente = []
    destino = [] # se define la lista de los elementos del destino
    if len(inicio) == 1:
        destino.append(inicio[0])
        puente.append(inicio[0])
        inicio.pop(0)
        tiempo += puente[0]
        print( f"\n{puente[0]} pasa puente -> {destino[0]} min" )
        print( f"Tiempo total: {tiempo} minutos")
        puente.pop() #eliminamos el elemento del puente porque ya lo paso
    if len(inicio) >= 2:
        puente.extend(sorted(inicio)[:2]) # obtiene los 2 menores de la lista y los manda al puente 
        destino = puente[:] # mandamos los elementos del destino al puente
        
        #vamos a remover todos los que ya se fueron al destino
        for elemento in destino:
            if elemento in inicio: #verificamos que el elemento este en el inicio
                inicio.remove(elemento) #remueve todos los elementos que se mandaron al destino en el inicio

        if tiempo == 0:
            tiempo = max(puente) #agrega el valor máximo existente en el puente
        else:
            tiempo += max(puente) #le suma el valor anterior de tiempo al nuevo max del puente 
        
        
        if len(inicio) == 0:
            print(f"({puente[0]}, {puente[1]}) pasan puente -> {max(puente)} min" )
            puente.clear()
            print(f"Tiempo total: {tiempo} minutos")
            sys.exit(0)   # código de salida 0 = OK, se sale
        elif len(inicio) > 2: #tenemos al menos con esta condición, 3 elementos en el inicio del puente
            print( f"\n({puente[0]}, {puente[1]}) pasa puente -> {max(puente)} min" )
            print( f"Tiempo: {tiempo} minutos")
            puente.clear() # se vacía el puente por si viene con elementos
            puente.append(min(destino)) #se vuelve a regresar el menor a dejar la antorcha
            inicio.extend(puente) # se agrega el elemento del puente al inicio
            tiempo += max(puente) # se le suma el tiempo
            destino.remove(min(destino)) # se quita el elemento que se mandó con la antorcha 
            print(f"{puente[0]} vuelve con antorcha <- {max(puente)} min")
            print(f"Tiempo: {tiempo} minutos")
            puente.clear() # se limpia el puente porque ya pasaron los elementos 
            puente.extend(sorted(inicio)[-2:]) # se le agregan los 2 elementos más grandes al puente para pasarlos al destino
            #se remueven esos elementos del inicio:
            for e in puente:
                inicio.remove(e)
            destino.extend(puente) # se agregan al destino los elementos más grandes
            tiempo += max(puente) # se le suma nuevamente el tiempo
            print(f"{puente[0], puente[1]} pasan puente -> {max(puente)} min" ) # se pasan los elementos
            puente.clear() #se limpia el puente
            print(f"Tiempo: {tiempo} minutos")
            puente.append(min(destino))
            inicio.extend(puente)
            destino.remove(min(destino))
            tiempo += max(puente)
            print(f"{puente[0]} vuelve con antorcha <- {max(puente)} min")
            print(f"Tiempo: {tiempo} minutos")
            puente.clear()
            if len(inicio) == 2:
                puente.extend(inicio) #agrega todos los elementos del inicio al puente
                inicio.clear()
                destino.extend(puente) #manda lo del puente al destino
                tiempo += max(puente) # se le suma el tiempo 
                print(f"{puente[0], puente[1]} pasan puente -> {max(puente)} min" )
                puente.clear()
                print(f"Tiempo total: {tiempo} minutos")
                sys.exit(0)   # código de salida 0 = OK, se sale

            while(len(inicio)>2): #esto es en caso de que el array aun contenga más elementos 
                """puente.append(min(destino)) #se regresa el más pequeño de los elementos al inicio
                inicio.extend(puente) #al inicio se vuelven a asignar los valores del puente
                tiempo += max(puente)
                destino.remove(min(destino)) # se quita el elemento que se mandó con la antorcha 
                print(f"{puente[0]} vuelve con antorcha <- {max(puente)} min")
                puente.clear() # se vacía el puente
                print(f"Tiempo: {tiempo} minutos")"""
                puente.append(min(inicio)) #agrega el elemento más pequeño para mandarlo con el más grande después
                inicio.remove(min(inicio)) #si se manda al puente, se quita del inicio
                puente.append(max(inicio)) #acá se agrega el mayor.
                inicio.remove(max(inicio)) #si se manda al puente, se quita del inicio
                destino.extend(puente) # se agrega al destino los elementos del puente.
                tiempo += max(puente)
                """mayores = sorted(inicio)[-2:]        # p.ej. [segundo_mayor, mayor]
                for e in mayores:
                    inicio.remove(e)                 # se sacan 'inicio'
                puente = mayores[:]                  # ahora puente = [a, b] (planito, sin anidar)
                destino.extend(puente)               # acumula en destino
                tiempo += max(puente)""" 
                print(f"{puente[0], puente[1]} pasan puente -> {max(puente)} min" )
                puente.clear()
                print(f"Tiempo: {tiempo} minutos")
                minD = min(destino)
                puente.append(minD) #ahora regresamos al chiquito con la antorcha
                inicio.append(minD) #se agregan los elementos del puente al inicio
                tiempo += max(puente)
                destino.remove(min(destino)) # se quita el elemento que se mandó con la antorcha 
                print(f"{puente[0]} vuelve con antorcha <- {max(puente)} min")
                puente.clear() # se vacía el puente
                print(f"Tiempo: {tiempo} minutos")
                if len(inicio) == 2:
                    puente.extend(inicio) #agrega todos los elementos del inicio al puente
                    inicio.clear()
                    destino.extend(puente) #manda lo del puente al destino
                    tiempo += max(puente) # se le suma el tiempo 
                    print(f"{puente[0], puente[1]} pasan puente -> {max(puente)} min" )
                    puente.clear()
                    print(f"Tiempo total: {tiempo} minutos")
                    sys.exit(0)   # código de salida 0 = OK, se sale
                else:
                    continue 
        elif len(inicio) == 2:
            print( f"\n({puente[0]}, {puente[1]}) pasa puente -> {max(puente)} min" )
            print( f"Tiempo: {tiempo} minutos")
            puente.clear() # se vacía el puente por si viene con elementos
            puente.append(min(destino)) #se vuelve a regresar el menor a dejar la antorcha
            inicio.extend(puente) # se agrega el elemento del puente al inicio
            tiempo += max(puente) # se le suma el tiempo
            destino.remove(min(destino)) # se quita el elemento que se mandó con la antorcha 
            print(f"{puente[0]} vuelve con antorcha <- {max(puente)} min")
            print(f"Tiempo: {tiempo} minutos")
            puente.clear() # se limpia el puente porque ya pasaron los elementos 
            puente.extend(sorted(inicio)[-2:]) # se le agregan los 2 elementos más grandes al puente para pasarlos al destino
            #se remueven esos elementos del inicio:
            for e in puente:
                inicio.remove(e)
            destino.extend(puente) # se agregan al destino los elementos más grandes
            tiempo += max(puente) # se le suma nuevamente el tiempo
            print(f"{puente[0], puente[1]} pasan puente -> {max(puente)} min" ) # se pasan los elementos
            print( f"Tiempo: {tiempo} minutos")
            puente.clear() #se limpia el puente
            puente.append(min(destino))
            inicio.extend(puente)
            tiempo += max(puente)
            destino.remove(min(destino))
            print( f"{puente[0]} vuelve con antorcha <- {max(puente)} min" )
            print( f"Tiempo: {tiempo} minutos")
            puente.clear()
            puente.extend(sorted(inicio)[:2])
            for e in puente:
                inicio.remove(e)
            destino.extend(puente)
            tiempo += max(puente)
            print(f"{puente[0], puente[1]} pasan puente -> {max(puente)} min" ) # se pasan los elementos
            puente.clear()
            print(f"Tiempo total: {tiempo} minutos")
            sys.exit(0) #ok termina programa 0
        elif len(inicio) == 1:
            print( f"({puente[0]}, {puente[1]}) pasa puente -> {max(puente)} min" )
            print( f"Tiempo: {tiempo} minutos")
            puente.clear()
            minD = min(destino)
            puente.append(minD)
            tiempo += max(puente)
            inicio.append(minD)
            destino.remove(minD)
            print( f"{puente[0]} vuelve con antorcha <- {max(puente)} min" )
            print( f"Tiempo: {tiempo} minutos")
            puente.clear()
            puente = inicio[:]
            tiempo += max(puente)
            destino.extend(puente)
            print( f"({puente[0]}, {puente[1]}) pasa puente -> {max(puente)} min" )
            print( f"Tiempo total: {tiempo} minutos")
            puente.clear()
            






    
#valores = []
valores = [int(x) for x in input('Inserte los valores (coloque solo el número separado por espacios): \n').split()]
#entrada = input('Valores (separados por espacio o coma): ')
#valores = [int(x) for x in entrada.replace(',', ' ').split()]
pasar_puente(*valores)


         
        

        



