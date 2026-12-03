from .models import CarMake, CarModel

def initiate():
    makes = [CarMake.objects.create(name=n, description=f"Great cars from {n}") for n in ["NISSAN","Mercedes","Audi","Kia","Toyota"]]
    data = [("Pathfinder","SUV",2023,0),("Qashqai","SUV",2023,0),("XTRAIL","SUV",2023,0),("A-Class","SUV",2023,1),("C-Class","SUV",2023,1),("E-Class","SUV",2023,1),("A4","SUV",2023,2),("A5","SUV",2023,2),("A6","SUV",2023,2),("Soriento","SUV",2023,3),("Carnival","SUV",2023,3),("Cerato","Sedan",2023,3),("Corolla","Sedan",2023,4),("Camry","Sedan",2023,4),("Kluger","SUV",2023,4)]
    for n,t,y,i in data: CarModel.objects.create(name=n, car_make=makes[i], type=t, year=y)
