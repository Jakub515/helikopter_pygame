import os
import sys
import pygame
import random
import time


def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")

    return os.path.join(base_path, relative_path)

class statystyka:
	def __init__(self):
		self.pociski = 0
		self.monety = 0
		self.game_start = time.time()
	def get_pociski(self):
		return self.pociski
	def get_monety(self):
		return self.monety
	def get_game_start(self):
		return self.game_start
	
	def add_pociski(self):
		self.pociski += 1
	def add_monety(self):
		self.monety += 1

skala_pocisku = [10, 10]

class pocisk:
	def __init__(self, windows, px = 0, py = 0, speed = 6):
		self.window = window
		self.px = px
		self.py = py
		self.speed = speed
		self.image2 = pygame.image.load(resource_path("images/niebieskie_kolo.png"))
		self.image2 = pygame.transform.scale(self.image2, skala_pocisku)
		self.window.blit(self.image2, [self.px, self.py])

	def fire(self):
		self.px = self.px + self.speed
		return self.px
	
	def pozycja_pocisku(self):
		return self.px, self.py, skala_pocisku[0], skala_pocisku[1]

	def show(self):
		self.window.blit(self.image2, [self.px, self.py])

class kulka:
	def __init__(self, windows, mx = 0, my = 0, speed = 6):
		self.window = window
		
		self.image3 = pygame.image.load(resource_path("images/moneta.png"))
		self.image3 = pygame.transform.scale(self.image3, [70, 70])
		self.my = random.randint(0, cyy - 70)
		self.mx = mx - 70
		#self.window.blit(self.image3, [self.px, self.py])

	def get_xyw(self):
		return self.mx, self.my,70

	def show(self):
		self.window.blit(self.image3, [self.mx, self.my])


#inicjalizacja listy do przechowywania pociskow
lista_pociskow = []

#inicjalizacja listy do przechowywania monet
lista_monet = []

#os.environ['SDL_VIDEO_X11_WMCLASS'] = 'directx'
#inicjalizacja biblioteki pygame
pygame.init()

#incjalizacja statystyk
stat = statystyka()

#ustawianie wielkosci ekranu na fullscreen
window = pygame.display.set_mode((800, 600), pygame.RESIZABLE)
#ustawianie dlugosci ekranu
#'cxx' = szerokosc
#'cyy' = wysokosc
cxx, cyy = pygame.display.get_surface().get_size()

#ustawianie zmiennej ran na True oraz ustawianie zmiennej xx i yy pozycja helikoptera na zero
running = True
px = 100
py = 100
yy = cyy / 2
xx = 0
dx = 0
dy = 0
l_trafionych_kulek = 0 
xy_steep = 8
clock = pygame.time.Clock()
#zaladowanie obrazku helikopter
image = pygame.image.load(resource_path("images/helicopter.png"))

#zmiana wielkosci obrazka
image = pygame.transform.scale(image, [50, 50])

#pozycja startowa obrazka helikopter
window.blit(image, [0, 0])

#ponowne wysylanie eventow z klawiatury po czasie w tym przypadku 15, 15
#pygame.key.set_repeat(1, 5)

#k = kulka(window, cxx, cyy, 0)
#lista_monet.append(k)
start_time = time.time()
interval = random.randint(1, 2)
#petla glowna do sprawdzania iventow i reagowania na nie
while (running == True):
	cxx, cyy = pygame.display.get_surface().get_size()
	events = pygame.event.get()
	for event in events:
		#sprawdzanie czy jest nacisniety jakis klawisz
		if event.type == pygame.QUIT:
			running = False
			sys.exit(0)
		elif event.type == pygame.KEYDOWN:
		    #key = pygame.key.get_pressed()
		    #wyjscie z okienka za pomoca ESC
			if event.key == pygame.K_ESCAPE:
				running = False
				#sys.exit(1)
	
	    	#sterowanie helikopterem
	   	 	#sprawdzanie eventu strzalka do gory
			if event.key == pygame.K_UP:
				if yy-xy_steep>0:
					dy = -xy_steep
	    	#sprawdzanie eventu strzalka w dol
			elif event.key == pygame.K_DOWN:
				if yy + 50 + xy_steep < cyy:
					dy = xy_steep
	    	#sprawdzanie eventu strzalka w prawo
			if event.key == pygame.K_RIGHT:
				if xx + 50 + xy_steep <cxx:
					dx = xy_steep
	    	#sprawdzanie eventu strzalka w lewo
			elif event.key == pygame.K_LEFT:
				if xx - xy_steep >0:
		   	 		dx = -xy_steep

	    	#sprawdzanie eventu spacja
			if event.key == pygame.K_SPACE:
	    		#tworzenie pojedynczego pocisku
				p = pocisk(window, xx + dx + image.get_width() - 3, yy + dy + image.get_height() / 2, 10)
				lista_pociskow.append(p)
				stat.add_pociski()
	    	#lista_pocikow.append(pocisk(window, 50, 50, 1))
		elif event.type == pygame.KEYUP:
	    	#key = p	ygame.key.get_pressed()
	    	#sprawdzanie eventu strzalka do gory lub dolu
			if event.key == pygame.K_UP or event.key == pygame.K_DOWN:
				dy = 0
	    	#sprawdzanie eventu strzalka w prawo lub lewo
			if event.key == pygame.K_RIGHT or event.key == pygame.K_LEFT:
				dx = 0

    #update pozycji helikoptera
	if xx + dx > 0 and xx + dx < cxx - 50:
		xx += dx
	if yy + dy > 0 and yy + dy < cyy - 50:
		yy += dy
			

	#losowanie monet
	carrent_time = time.time()
	if (carrent_time - start_time >= interval):
		k = kulka(window, cxx, cyy, 0)
		lista_monet.append(k)
		start_time = carrent_time
		interval = random.randint(1,2)


    # Instalowanie koloru tla
	color = (0, 0, 200)
 
    # zmienianie surfeca koloru
	window.fill(color)
	#pygame.display.flip()
	
	for ii in lista_pociskow:
		ii.fire()
		xp,yp,dp,szp = ii.pozycja_pocisku()
		if xp > cxx:
			lista_pociskow.remove(ii)
		else:
			ii.show()
		for mm in lista_monet:
			xm,ym,wm = mm.get_xyw()
			if (xp + dp >= xm and yp >= ym and yp + szp <= ym + wm):
				lista_monet.remove(mm)
				stat.add_monety()

	for mm in lista_monet:
		mm.show()
       
	#if (len(lista_monet)):
		#lista_monet[0].show()
    #ustawianie pozycji obrazka za pomoca zmiennej xx i yy
	window.blit(image, [xx, yy])

	pygame.display.update()
	clock.tick(60)
    
pygame.quit()
print("ilosc strzalow: "+str(stat.get_pociski()))
print("ilosc zestrzelonych monet: "+str(stat.get_monety()))
