class SpringPendulum(object):
    def __init__(self, x, y, l, objetl, mass, start_angle):
        self.anchor = PVector(x, y)
        self.leng = l
        self.r = objetl-self.leng
        self.k = 0.1
        self.m = mass
        self.angle = start_angle
        self.damping = 0.995
        
        self.location = PVector(0,0)
        self.rVelocity = 0
        self.aVelocity = 0
        
    def update_anchor(self, x, y):
        self.anchor = PVector(x, y)
        
    def go(self):
        print("A")
        self.updatePhysics()
        print("B")
        self.display()
        
    def updatePhysics(self):
        print("ok1")
        gravity = 0.4

        rAcceleration = (-self.k*(self.r - self.leng))/self.m
        self.rVelocity += rAcceleration
        self.rVelocity *= self.damping
        self.r += self.rVelocity
        print("ok2")
        aAcceleration = (-gravity *sin(self.angle))/self.r
        self.aVelocity += aAcceleration
        self.aVelocity *= self.damping
        self.angle += self.aVelocity
        print("ok3")
        self.location.x = self.anchor.x + self.r*sin(self.angle)
        self.location.y = self.anchor.y + self.r*cos(self.angle)
        
        
    def display(self):
        fill(100)
        rectMode(CENTER)
        rect(self.anchor.x, self.anchor.y, 10, 10)
        
        fill(150)
        noStroke()
        ellipse(self.location.x, self.location.y, 24, 24)
        
        stroke(0)
        strokeWeight(4)
        line(self.anchor.x, self.anchor.y, self.location.x, self.location.y)
        
