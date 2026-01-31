from grid import Grid
from particle import SandParticle
class Simulation:
    def __init__(self,width,height,cell_size):
        self.grid=Grid(width,height,cell_size)
    def draw(self, window):
        self.grid.draw(window)
    def addParticle(self, row, column):
        self.grid.addParticle(row,column,SandParticle)
    def removeParticle(self,row,column):
        self.grid.removeParticle(row,column)
    def update(self):
        for row in range(self.grid.rows-2,-1,-1):
            for column in range(self.grid.columns):
                particle = self.grid.getCell(row, column)
                if particle is not None:
                    newPosition = particle.update(self.grid, row, column)
                    if newPosition!=(row, column):
                        self.grid.setCell(newPosition[0],newPosition[1],particle)
                        self.grid.removeParticle(row,column)