
import pygame
from pygame import mixer
from fighters import dibujar, crear_jugador, mover,actualizar
# incializacion de pygame
pygame.init()

# ventana del juego
Pantalla_ancho = 1000
Pantalla_altura = 600
pantalla = pygame.display.set_mode((Pantalla_ancho,Pantalla_altura))
pygame.display.set_caption("Juego de Pelea")

# control de framerate
reloj = pygame.time.Clock() # reloj que controla el tiempo de cada frame en el juego
FPS = 60 # 60 Fotogramas por segundo

#   Colores (RGB)
ROJO =(255,0,0)
AMARILLO=(255,255,0)
BLANCO=(255,255,255)

# Variables del juego
introRecuento = 3 # cuenta regresiva inicial
ultimaActualizacionRecuento = pygame.time.get_ticks()
marcador = [0,0] 
ronda = False
reactualizacionRonda=2000

# Datos de  peleadores

#Guerrero 
TamañoGuerrero = 162 #tamaño original de sprite
EscalaGuerrero = 4 # multiplica el sprite para dar el tamaño adecuado
AlinearGuerrero =[70,40] # alinea el peleador
DatosGuerrero = [TamañoGuerrero, EscalaGuerrero, AlinearGuerrero]

#Mago
TamañoMago = 250
EscalaMago = 3
AlinearMago =[110,90]
DatosMago = [TamañoMago, EscalaMago, AlinearMago]



# Música y sonidos

pygame.mixer.music.load("assets/audio/music.mp3")
pygame.mixer.music.set_volume(0.5)
pygame.mixer.music.play(-1, 0.0, 5000)

sable_sonido= pygame.mixer.Sound("assets/audio/sword.wav")
sable_sonido.set_volume(0.5)

vaculo_magico_sonido = pygame.mixer.Sound("assets/audio/magic.wav")
vaculo_magico_sonido.set_volume(0.75)

#       Imagenes
imagenes_guerrero = pygame.image.load("assets/images/warrior/Sprites/warrior.png").convert_alpha()
imagenes_mago= pygame.image.load("assets/images/wizard/Sprites/wizard.png").convert_alpha()
victoria_img = pygame.image.load("assets/images/icons/victory.png").convert_alpha()

# cargar la imagen de la pantalla del juego
fondo_image = pygame.image.load("assets/images/background/background.jpg").convert_alpha()
escalar_imagen = pygame.transform.scale(fondo_image,(Pantalla_ancho,Pantalla_altura))


# Animaciones: accion por frames

PasosAnimacionGuerrero = [10, 8, 1, 7, 7, 3, 7] # aqui obtengo la catidad de frames para hacer una accion como saltar atacar o caminar, para cear movimiento --- animacion
PasosAnimacionMago = [8, 8, 1, 8, 8, 3, 7]

# Fuentes

fuente_cuenta_re = pygame.font.Font("assets/fonts/turok.ttf", 80)
fuente_marcador = pygame.font.Font("assets/fonts/turok.ttf", 30)

#Funciones de interfaz
def dibujar_Texto(texto, fuente, texto_color, x, y):
    img = fuente.render(texto, True, texto_color)
    pantalla.blit(img,(x,y))

# funcion de  dibujar fondo de pantalla principal
def dibujar_fondo():
    pantalla.blit(escalar_imagen, (0,0))
    
# funcion barra de vida
def dibujar_barra_vida(vida, x, y):
    totalVida = vida/100 
    pygame.draw.rect(pantalla, BLANCO, (x - 2, y - 2, 404, 34))  # borde
    pygame.draw.rect(pantalla, ROJO, (x, y, 400, 30))            # fondo
    pygame.draw.rect(pantalla, AMARILLO, (x, y, 400 * totalVida, 30)) # vida
    

    
#crear instancias de los peleadores
peleador_1= crear_jugador(1,200,400,False,DatosGuerrero,imagenes_guerrero, PasosAnimacionGuerrero, sable_sonido)
peleador_2 = crear_jugador(2, 600,400,True,DatosMago, imagenes_mago, PasosAnimacionMago, vaculo_magico_sonido) 

ejecutandoJuego = True

while ejecutandoJuego:
    reloj.tick(FPS)
    #dibujar fondo
    dibujar_fondo()
    # barras de vidas
    dibujar_barra_vida(peleador_1["vida"], 20, 20)
    dibujar_barra_vida(peleador_2["vida"], 580, 20)
    # marcador
    dibujar_Texto("P1: " + str(marcador[0]), fuente_marcador, ROJO, 20, 60)
    dibujar_Texto("P2: " + str(marcador[1]), fuente_marcador, ROJO, 580, 60)
   
    # Cuenta regresiva
    if introRecuento <=0:
        
        mover(peleador_1, Pantalla_ancho, Pantalla_altura, peleador_2,ronda)
        mover(peleador_2, Pantalla_ancho, Pantalla_altura, peleador_1,ronda)
    else:
        dibujar_Texto(str(introRecuento), fuente_cuenta_re, ROJO, Pantalla_ancho / 2, Pantalla_altura / 3)
        if (pygame.time.get_ticks() - ultimaActualizacionRecuento) >= 1000:
            introRecuento -= 1
            ultimaActualizacionRecuento = pygame.time.get_ticks()
    
    # Actualizar estado de peleadores
    actualizar(peleador_1)
    actualizar(peleador_2)
    
    #dibuja el peleador que resive dos parametros la instancia del peleador y la pantalla donde se va ubicar
    dibujar(peleador_1,pantalla)
    dibujar(peleador_2, pantalla)
    
      # Revisar fin de ronda
    if not ronda:
        if not peleador_1["esta_vivo"]:
            marcador[1] += 1
            rounda= True
            tiempo_ronda = pygame.time.get_ticks()
        elif not peleador_2["esta_vivo"]:
            marcador[0] += 1
            ronda = True
            tiempo_ronda = pygame.time.get_ticks()
    else:
        pantalla.blit(victoria_img, (360, 150))
        if pygame.time.get_ticks() - tiempo_ronda > reactualizacionRonda:
            ronda = False
            introRecuento = 3
            peleador_1= crear_jugador(1,200,400,False,DatosGuerrero,imagenes_guerrero, PasosAnimacionGuerrero, sable_sonido)
            peleador_2 = crear_jugador(2, 600,400,True,DatosMago, imagenes_mago, PasosAnimacionMago, vaculo_magico_sonido) 
    
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            ejecutandoJuego = False
    pygame.display.update()
    
#salida del juego
pygame.quit()

