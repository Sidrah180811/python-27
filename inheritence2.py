class person():
    def __init__(self, name, id_number):
        self.name= name
        self.id_number= id_number
    def display(self):
        print(self.name)
        print(self.id_number)

class employee(person):
    def __init__(self, name, id_number, salary, post):
        self.salary= salary
        self.post= post

        person.__init__(self, name, id_number)

employee1= employee("Tom", 1000362, 1000000, 'intern')
employee1.display()
print(employee1.name, employee1.id_number, employee1.salary, employee1.post)