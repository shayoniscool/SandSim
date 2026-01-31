import random
import colorsys

class SandParticle:
    def __init__(self):
        self.color=self.randomColor()
    
    def randomColor(self):
        #play around with these numbers
        hue = random.uniform(0.1,0.12)
        saturation = random.uniform(0.5,0.7)
        value = random.uniform(0.6,0.8)
        r, g, b= colorsys.hsv_to_rgb(hue, saturation, value)
        return int(r*255), int(g*255), int(b*255)
    
    def update(self, grid, row, column):
        if grid.isCellEmpty(row+1,column):
            return row+1,column
        else:
            offsets=[-1,1]
            random.shuffle(offsets)
            for offset in offsets:
                newColumn = column+offset
                if grid.isCellEmpty(row+1,newColumn):
                    return row+1, newColumn
        return row, column