class engine():
    engineType = 'V12 TT'
    def common(self):
        print("In common engine")
    def getEngine(self):
        print("In engine class", self.engineType)
        return(self.engineType)

class wheels():
    wheelType = 'Semislicks'
    def common(self):
        print("In common wheels")

    def getWheels(self):
        print("In wheels class", self.wheelType)
        return(self.wheelType)


class transmission():
    transmissionType = 'DCT'
    def common(self):
        print("In common transmission")  

    def getTransmission(self):
        print("In transmission class", self.transmissionType)
        return(self.transmissionType)

class car(engine,transmission, wheels):
    def getCar(self):
        self.engineType = super().getEngine()
        self.wheelType = super().getWheels()
        self.transmissionType = super().getTransmission()
        return(self.engineType, self.wheelType, self.transmissionType)

car1 = car()
print(car1.getCar())
car1.common()