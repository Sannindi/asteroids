from circleshape import * 
from constants import *

class Shot(CircleShape):
	def __init__(self, x, y, radius):
		super().__init__(x,y,SHOT_RADIUS)
		self.velocity = 0

	def draw(self,surface):
		pygame.draw.circle(surface,"red",self.position,self.radius,LINE_WIDTH)

	def update(self, dt):
		self.position += self.velocity * dt