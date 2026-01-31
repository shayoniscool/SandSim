import pygame
lavender=(41, 44, 60)
class Grid:
    def __init__(self,width,height,cellSize):
        self.rows = height//cellSize
        self.columns = width//cellSize
        self.cellSize = cellSize
        self.cells=[[None for i in range(self.columns)] for i in range(self.rows)]
    
    def draw(self,window):
        for row in range(self.rows):
            for column in range(self.columns):
                Help=lavender
                particle = self.cells[row][column]
                if particle is not None:
                    Help = particle.color
                pygame.draw.rect(window, Help, (column*self.cellSize,row*self.cellSize,self.cellSize-1,self.cellSize-1))
    
    def addParticle(self,row,column,particleType):
        if 0 <= row <self.rows and 0<= column <self.columns:
            self.cells[row][column]=particleType()
    
    def removeParticle(self,row,column):
        if 0 <= row <self.rows and 0<= column <self.columns:
             self.cells[row][column]=None
    
    def isCellEmpty(self, row, column):
        if 0 <= row <self.rows and 0<= column <self.columns:
            if self.cells[row][column] is None:
                return True
        return False
    def setCell(self, row, column, particle):
        if not(0<=row<self.rows and 0 <=column<self.columns):
            return
        self.cells[row][column] = particle
    def getCell(self, row, column):
        if 0<=row<self.rows and 0 <=column<self.columns:
            return self.cells[row][column]
        return None