#import bibliotek
import sys
import pygame
import random
import time

#inicjalizacja biblioteki pygame
pygame.init()

#ustawianie wielkosci ekranu na fullscreen
window = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)

#ustawianie dlugosci ekranu
#'w' = szerokosc
#'h' = wysokosc
cxx, cyy = pygame.display.get_surface().get_size()

#ustawianie zmiennej ran na True oraz ustawianie zmiennej xx i yy pozycja helikoptera na zero
running = True
yy = 0
xx = 0

#zaladowanie obrazku helikopter
image = pygame.image.load("helicopter.png")

#zmiana wielkosci obrazka
image = pygame.transform.scale(image, [50, 50])

#pozycja startowa obrazka helikopter
window.blit(image, [0, 0])

#ponowne wysylanie eventow z klawiatury po czasie w tym przypadku 15, 15
pygame.key.set_repeat(15, 15)

#petla glowna do sprawdzania iventow i reagowania na nie
while (running == True):
    events = pygame.event.get()
    for events in events:
	#wyjscie z okienka za pomoca ESC
	if pygame.key.get_pressed() [pygame.K_ESCAPE]:
	    sys.exit(1)
	#sterowanie helikopterem

	#sprawdzanie eventu strzalka do gory
	if pygame.key.get_pressed() [pygame.K_UP]:
	    if yy-3>0:
		yy -= 3

	#sprawdzanie eventu strzalka w dol
	elif pygame.key.get_pressed() [pygame.K_DOWN]:
	    if yy + 50 + 3 < cyy:
		yy +=3
	
	#sprawdzanie eventu strzalka w prawo
	if pygame.key.get_pressed() [pygame.K_RIGHT]:
	    if xx + 50 + 3 <cxx:
		xx +=3

	#sprawdzanie eventu strzalka w lewo
	elif pygame.key.get_pressed() [pygame.K_LEFT]:
	    if xx -3  >0:
		xx -=3

	
	window.fill([0, 0, 0])

	# Instalowanie koloru tla
	color = (0, 0, 200)
 
	# zmienianie surfeca koloru
	window.fill(color)
	pygame.display.flip()
	
	#ustawianie pozycji obraka za pomoca zmiennej xx i yy
	window.blit(image, [xx, yy])
	
	
	
    pygame.display.update()

pygame.quit()
