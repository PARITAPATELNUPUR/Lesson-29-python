class BMW():
    def founder(self):
        print("The founders of BMW are Franz Josef Popp and Camillo Castiglioni.")

    def country(self):
        print("BMW whose full name is Bayersiche Motoren Werke is from Germany.")

    def colours(self):
        print("The colours of BMW are a range of white, red, blue, grey and black.")

class Ferrari():
    def founder(self):
        print("Ferrari is founded by Enzo Ferrari.")

    def country(self):
        print("Ferrari is from Italy.")

    def colours(self):
        print("The colours of Ferrari are similar to BMW.")

obj_bmw = BMW()
obj_ferrari = Ferrari()

for vehicle in (obj_bmw, obj_ferrari):
    vehicle.founder()
    vehicle.country()
    vehicle.colours()