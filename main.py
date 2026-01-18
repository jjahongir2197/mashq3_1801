class Patient:
    def __init__(self, name, problem):
        self.name = name
        self.problem = problem


class Hospital:
    def __init__(self):
        self.queue = []

    def add_patient(self, patient):
        self.queue.append(patient)
        print("Bemor navbatga qo‘shildi")

    def show_queue(self):
        if not self.queue:
            print("Navbat yo‘q")
        for i, p in enumerate(self.queue):
            print(i + 1, p.name, "-", p.problem)

    def call_next(self):
        if self.queue:
            p = self.queue.pop(0)
            print("Qabul qilindi:", p.name)
        else:
            print("Navbat bo‘sh")


hospital = Hospital()

while True:
    print("\n1. Bemor qo‘shish")
    print("2. Navbatni ko‘rish")
    print("3. Keyingisini chaqirish")
    print("0. Chiqish")

    c = input("Tanlang: ")

    if c == "1":
        name = input("Ism: ")
        problem = input("Muammo: ")
        hospital.add_patient(Patient(name, problem))
    elif c == "2":
        hospital.show_queue()
    elif c == "3":
        hospital.call_next()
    elif c == "0":
        break
