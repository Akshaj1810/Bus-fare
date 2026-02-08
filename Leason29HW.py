class vehicle:
    def __init__(self,capacity):
        self.capacity=capacity

    
    def fare (self):
        return self.capacity*100
    


class bus(vehicle):
    def __init__(self,capacity):
        super().__init__(capacity)

    def fare (self):
        total_fare=super().fare()
        maintainance=0.10*total_fare
        return total_fare+maintainance
    
o=bus(50)
total_fare=o.fare()
print(total_fare)


