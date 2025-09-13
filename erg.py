class Employee:
    def __init__(self, name, number): 
        self.name = name
        self.__number = number  

    def set_name(self, name):
        self.name = name
    def get_name(self):
        return self.name  
    def set_number(self, number):
        self.__number = number
    def get_number(self):
        return self.__number


class ProductionWorker(Employee):
    def __init__(self, name, number, shift, hourly_pay):
        super().__init__(name, number) 
        self.__shift = shift
        self.__hourly_pay = hourly_pay

    def set_shift(self, shift):
        self.__shift = shift
    def get_shift(self):
        return self.__shift
    def set_hourly_pay(self, hourly_pay):
        self.__hourly_pay = hourly_pay
    def get_hourly_pay(self):
        return self.__hourly_pay


name = input("Employee name: ")
number = input("Employee number: ")
shift = int(input("Shift number (1 for day, 2 for night): "))
hourly_pay = float(input("Hourly pay rate: "))

worker = ProductionWorker(name, number, shift, hourly_pay)

print("\nEmployee Details:")
print(f"Name: {worker.get_name()}")
print(f"Employee Number: {worker.get_number()}")
print(f"Shift: {'Day' if worker.get_shift() == 1 else 'Night'}")
print(f"Hourly Pay Rate: ${worker.get_hourly_pay():.2f}") 
