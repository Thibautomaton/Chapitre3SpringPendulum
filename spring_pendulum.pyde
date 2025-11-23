from Spring import SpringPendulum

def setup():
    size(600,600)
    global sp, sp2
    
    sp = SpringPendulum(width/2, 10, 150, 250, 2, PI/4)
    
    sp2 = SpringPendulum(sp.location.x, sp.location.y, 200, 400, 4, PI/2)
    
def draw():
    background(255)
    global sp, sp2
    
    sp.go()
    
    sp2.update_anchor(sp.location.x, sp.location.y)
    sp2.go()
