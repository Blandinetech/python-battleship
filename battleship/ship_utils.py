class Point:
    """
    This class represents a point on the Battleship board.
    A Point has two coordinates, x and y. It will be used in the game
    to check the location of ships and to compare positions.
    Two points are equal if their x and y values match.
    """
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __str__(self):
        return f'Point({self.x}, {self.y})' 
    
    def __repr__(self):
        return f'Point({self.x}, {self.y})'
    
   
    def __eq__(self, value):
        if not isinstance(value, Point):
            return NotImplemented
        return self.x == value.x and self.y == value.y
        
        

class Ship:
    """
    This class represents a ship in the Battleship game.
    A Ship object has a name, a list of Point objects that define
    its position on the board, and a list of hits that is empty at the beginning.
    The check_hit method checks if a given point is part of the ship's coordinates
    and records the hit if it has not been hit before. The ship is considered sunk
    when the number of recorded hits is equal to the number of coordinates it occupies.
    """
    
    def __init__(self, name, coordinates):
        self.name = name
        self.hits = []
        self.size = len(coordinates)
        # using the shorthand for creating a list
        self.coordinates = [Point(x, y) for x, y in coordinates]


    def __str__(self):
        return f'Ship({self.name}, {self.coordinates})'
    
    def __repr__(self):
        return f'Ship({self.name}, {self.coordinates})'
        

    def check_hit(self, point):
        if point in self.coordinates and point not in self.hits:
            self.hits.append(point)
            return True
        return False
    
    def is_sunk(self):
        return len(self.hits) == len(self.coordinates)
           