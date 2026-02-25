# create class
class Vehicle:
    #create init method
    def _init_(self,max_speed,mileage):
        # Bind the arguments
        self.max_speed = max_speed
        self.mileage= mileage

# Object Creation
modelX= Vehicle(240,18)

# Access the variables incside init method
print("Model Max Speed:",modelX.max_speed)
print("Model Mileage:",modelX.mileage)