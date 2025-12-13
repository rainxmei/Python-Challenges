class Robot:
    DIRECTIONS = ["NORTH","EAST","SOUTH","WEST"]

    MOVEMENT = {
        "NORTH": (0, 1),
        "EAST": (1, 0),
        "SOUTH": (0, -1),
        "WEST": (-1, 0)
    }

    def __init__(self,x=7,y=3,direction="NORTH"):
        self.x = x
        self.y = y
        self.direction = direction

    def __str__(self):
        return f"position: ({self.x}, {self.y}), facing: {self.direction}"

    def turn_right(self):
        position_index = self.DIRECTIONS.index(self.direction)
        self.direction = self.DIRECTIONS[(position_index + 1) % 4]

    def turn_left(self):
        position_index = self.DIRECTIONS.index(self.direction)
        self.direction = self.DIRECTIONS[(position_index - 1) %4]

    def advance(self):
        dx,dy = self.MOVEMENT[self.direction]
        self.x += dx
        self.y += dy

    def execute(self,instruction):
        for i in instruction:
            if i == "R":
                self.turn_right()
            elif i == "L":
                self.turn_left()
            elif i == "A":
                self.advance()
            else:
                raise ValueError(f"Invalid instruction: {i}")
            
    def position(self):
        return (self.x, self.y, self.direction)
    

instruksi = "RAALAL"
robot = Robot()
print(robot.position())
robot.execute(instruksi)
print(robot.position())

    




        

    