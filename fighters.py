import pygame

#funcion crear jugador o peleador

def crear_jugador(jugador, x,y,voltear,datos, hoja_imagenes,pasos_animacion,sonido):
    tamaño, escala_imagen, alinear = datos
    
    #diccionario de items del peleador
    peleador = {
        #Indetificador del jugador
        "jugador":jugador,
        
        # Tamaño y escala del sprite
        "tamaño": tamaño,
        "escala_imagen": escala_imagen,
        "alinear": alinear,

        # Dirección (False = derecha, True = izquierda)
        "voltear": voltear,
        
         # Lista de animaciones cargadas desde el sprite sheet
        "lista_animacion": cargar_imagenes(hoja_imagenes, tamaño,pasos_animacion,escala_imagen),
        "accion": 0,  # Estado actual de animación
        "indice_fotograma": 0,  # Fotograma actual
        "actualizar_tiempo": pygame.time.get_ticks(),  # Tiempo para controlar animación
        #Rectangulo para colisiones y posicion
        "rect": pygame.Rect((x,y,80,180)),
        "vel_y": 0, #velocidad vertical de salto y caida
        # movimiento y combate
        "corriendo": False,
        "saltar": False,
        "atacando": False,
        "tipo_ataque": 0,
        "retraso_ataque":0,
        #Efecto de sonido
        "sonido_ataque": sonido,
        
        # estado de daño y vida
        "golpear":False,
        "vida":100,
        "esta_vivo":True,
        
        # Imagen actual que se dibuja en pantalla
        "imagen": None,
    }
     # Definir sprite inicial
    peleador["imagen"] = peleador["lista_animacion"][peleador["accion"]][peleador["indice_fotograma"]]
    return peleador

# Cargar animaciones desde la hoja de imagenes
def cargar_imagenes(hoja_imagenes, tamaño, pasos_animacion, escala_imagen):
    lista_animacion = []
    for y, animacion in enumerate(pasos_animacion):
        imagen_list = []
        for x in range(animacion): 
            # Recortar solo un frame del sprite sheet (ej: arriba a la izquierda)
            imagen = hoja_imagenes.subsurface((x * tamaño, y * tamaño, tamaño, tamaño))
            imagen = pygame.transform.scale(imagen, (tamaño * escala_imagen, tamaño * escala_imagen))
            imagen_list.append(imagen)
        lista_animacion.append(imagen_list)
    return lista_animacion



#Movimiento y control del peleador
def mover(peleador,pantalla_ancho, pantalla_alto, objetivo,ronda):
    Velocidad = 10
    Gravedad = 2
    Moverx = 0
    Movery = 0
    peleador["corriendo"] = False
    peleador["tipo_ataque"]=0
    
    # Leer teclas presionadas
    tecla = pygame.key.get_pressed()
    
    # Movimiento
    if not peleador["atacando"] and peleador["esta_vivo"] and not ronda:
        
        if peleador["jugador"]==1: # controles jugador 1
            
            if tecla[pygame.K_a]: # izquierda
                Moverx = -Velocidad
                peleador["corriendo"] = True
            if tecla[pygame.K_d]: # derecha
                Moverx = Velocidad
                peleador["corriendo"] = True
            if tecla[pygame.K_w] and not peleador["saltar"]:
                peleador["vel_y"]=-30
                peleador["saltar"]=True
                #teclas de ataque
            if tecla[pygame.K_r] or tecla[pygame.K_t]: # ataques
                ataque(peleador, objetivo)
                if tecla[pygame.K_r]:
                    peleador["tipo_ataque"] = 1   # ataque tipo 1 
                else:
                    peleador["tipo_ataque"] = 2   # ataque tipo 2 
        # Movimiento del jugador 2
        if peleador["jugador"]==2: # controles jugador 2
            
            if tecla[pygame.K_LEFT]: # izquierda
                Moverx = -Velocidad
                peleador["corriendo"] = True
            if tecla[pygame.K_RIGHT]: # derecha
                Moverx = Velocidad
                peleador["corriendo"] = True
            if tecla[pygame.K_UP] and not peleador["saltar"]:
                peleador["vel_y"]=-30
            
                peleador["saltar"]=True

    
    # Gravedad
    peleador["vel_y"] += Gravedad
    Movery += peleador["vel_y"]
    
    # mantener el peleador dentro de la pantalla
    if peleador["rect"].left + Moverx < 0:
        Moverx=-peleador["rect"].left
    if peleador["rect"].right + Moverx > pantalla_ancho:
        Moverx = pantalla_ancho - peleador["rect"].right
    if peleador["rect"].bottom + Movery >= pantalla_alto - 110:
         peleador["vel_y"] = 0
         peleador["saltar"] = False
         Movery = pantalla_alto - 110 - peleador["rect"].bottom
    
    # Mirar hacia el oponente 
    peleador["voltear"] = objetivo["rect"].centerx < peleador["rect"].centerx
    # retraso de ataque
    if peleador["retraso_ataque"] > 0:
        peleador["retraso_ataque"]-=1
    # Actualizacion de posicion
    peleador["rect"].x += Moverx
    peleador["rect"].y += Movery
    
# Actualizar estado del peleador
def actualizar(peleador):
    # cambiar animacion segun el estado del peleador
    if peleador["vida"] <= 0:
        peleador["vida"] = 0
        peleador["esta_vivo"]=False
        actualizar_accion(peleador,6)
    elif peleador["golpear"]:
        actualizar_accion(peleador, 5)  # Golpe recibido
    elif peleador["atacando"]:
        actualizar_accion(peleador, 3 if peleador["tipo_ataque"] == 1 else 4)  # Ataque
    elif peleador["saltar"]:
        actualizar_accion(peleador, 2)  # Salto
    elif peleador["corriendo"]:
        actualizar_accion(peleador, 1)  # Correr
    else:
        actualizar_accion(peleador, 0)  # Idle
    #control de animaciones
    retraso_animacion = 50
    peleador["imagen"] = peleador["lista_animacion"][peleador["accion"]][peleador["indice_fotograma"]]
    if pygame.time.get_ticks()-peleador["actualizar_tiempo"] > retraso_animacion:
        peleador["indice_fotograma"]+= 1
        peleador["actualizar_tiempo"]=pygame.time.get_ticks()
    # reiniciar animacion
    if peleador["indice_fotograma"] >= len(peleador["lista_animacion"][peleador["accion"]]):
        # peleador["indice_fotograma"] = 0
        if not peleador["esta_vivo"]:
            peleador["indice_fotograma"] = len(peleador["lista_animacion"][peleador["accion"]]) - 1
        else:
            peleador["indice_fotograma"] = 0
            if peleador["accion"] in [3, 4]:
                peleador["atacando"] = False
                peleador["retraso_ataque"] = 20
            if peleador["accion"] == 5:
                peleador["golpear"] = False
                peleador["atacando"] = False
                peleador["retraso_ataque"] = 20



# ataque de un luchador
def ataque(peleador, objetivo):
    if peleador["retraso_ataque"] == 0:
        peleador["atacando"]=True
        peleador["sonido_ataque"].play()
        # Crear area de ataque(golpearbox)
        rect_ataque = pygame.Rect(peleador["rect"].centerx-(2*peleador["rect"].width*peleador["voltear"]),
                                  peleador["rect"].y,
                                  2*peleador["rect"].width,
                                  peleador["rect"].height,
                                  )
        # Dibuja el área de ataque para visualizarla
        pygame.draw.rect(pygame.display.get_surface(), (0, 255, 0), rect_ataque)
        
        
        if rect_ataque.colliderect(objetivo["rect"]):
            objetivo["vida"]-=10
            objetivo["golpear"]=True
        
#cambiar animacion del peleador
def actualizar_accion(peleador, nueva_accion):
    if nueva_accion != peleador["accion"]:
        peleador["accion"]=nueva_accion
        peleador["indice_fotograma"]=0
        peleador["actualizar_tiempo"]=pygame.time.get_ticks()

#funcion que dibuja al peleador    
def dibujar(peleador, pantalla):
    pygame.draw.rect(pantalla,(255,0,0), peleador["rect"])
    
    img = pygame.transform.flip(peleador["imagen"], peleador["voltear"],False)
    pantalla.blit(
    img,
    (
        peleador["rect"].x - (peleador["alinear"][0] * peleador["escala_imagen"]),
        peleador["rect"].y - (peleador["alinear"][1] * peleador["escala_imagen"]),
    ),
)
 
    
   
    