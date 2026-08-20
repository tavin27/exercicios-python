information_people = [{"name": "Giovanna", "age": 21, "city": "São Paulo"},
{"name": "Cristiano", "age": 19, "city": "Rio de Janeiro"},
{"name": "Heitor", "age": 15, "city": "Maceio"}
]

def prepare_filter(age_minimum):
    return lambda a: a["age"] >= age_minimum
    
of_age = prepare_filter(18)

people_filters = list(filter(of_age, information_people))
    

order_name = sorted(people_filters, key=lambda  n: n["age"], reverse=True)

def process_people(**kwargs):
    print(kwargs["name"], kwargs["age"], kwargs["city"])

for dict in order_name:
    print(dict)
    process_people(**dict)
    


