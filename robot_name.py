import random

x = "abcdefghijklmnopqrstuvwxyz"
huruf = x.upper()
angka = "0123456789"

class robot:
    used_name = set()
    def __init__(self):
        self.name = self.nama()

    def nama(self):
        nama_robot = ""
        while True:
            for _ in range(2):
                tmp = random.choice(huruf)
                nama_robot += tmp
            for _ in range(3):
                tmp = random.choice(angka)
                nama_robot += tmp

            if nama_robot not in robot.used_name:
                robot.used_name.add(nama_robot)
                return nama_robot
            
robot1 = robot()
robot2 = robot()

print(robot1.name)
print(robot2.name)
            
        



