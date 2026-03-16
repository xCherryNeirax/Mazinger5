# Example file showing a circle moving on screen
import pygame
import time
import Mazinger

# Añadir aquí las importaciones del armamento.
import Planeador
import Alas
import FuegoPecho
import PuñosFuera
import RayosFotónicos
import VientosHuracanados

# pygame setup
pygame.init()
screen = pygame.display.set_mode((700, 800))
running = True

maz=Mazinger.Mazinger(screen)

# Incorporar aquí el armamento con pares de líneas como éstos.
planeador= Planeador.Planeador()
alas=Alas.Alas()
fuego=FuegoPecho.FuegoPecho()
puños=PuñosFuera.PuñosFuera()
rayos=RayosFotónicos.RayosFotónicos()
vientos=VientosHuracanados.VientosHuracanados()

maz.incorpora(planeador)
maz.incorpora(alas)
maz.incorpora(fuego)
maz.incorpora(puños)
maz.incorpora(rayos)
maz.incorpora(vientos)

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    maz.arm(screen)
    time.sleep(0.5)
    maz.desactiva(screen)
    time.sleep(0.5)
    maz.sigArm()
