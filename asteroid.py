from circleshape import * 
from constants import *
from logger import log_event
import random

class Asteroid(CircleShape):
	def __init__(self, x, y, radius):
		super().__init__(x,y,radius)

	def draw(self,surface):
		pygame.draw.circle(surface,"white",self.position,self.radius,LINE_WIDTH)

	def update(self, dt):
		self.position += self.velocity * dt

	def split(self):
		self.kill()
		if self.radius <= ASTEROID_MIN_RADIUS:
			return
		log_event("asteroid_split")
		rand = random.uniform(20,50)
		newAngleA = self.velocity.rotate(rand)
		newAngleB = self.velocity.rotate(-rand)
		newRadius = self.radius - ASTEROID_MIN_RADIUS
		newAsteroidA = Asteroid(self.position[0],self.position[1],newRadius)
		newAsteroidB = Asteroid(self.position[0],self.position[1],newRadius)
		newAsteroidA.velocity = newAngleA * 1.2
		newAsteroidB.velocity = newAngleB * 1.2
