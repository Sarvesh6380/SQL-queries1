import json
'''
food_rating = { 'organic dog food':2 , 'Human food':10 }
json.dumps(food_rating)
print(food_rating)


person={
    'name':'Sarvesh',
    'isTall':'True',
    'Hobbies':['E-Sports','Travelling','Riding'],
    'age': 22,
    'address':{
        'work': None,
        'home':['India','Mumbai']
    },
    'friends':[
        {
            'name':'Om',
            'Hobbies':['eating','sleeping','reading']
        },
        {
            'name':'Krish',
            'Hobbies':['running','swimming']
        }
    ]
}
with open('hello_person.json',mode='w',encoding='utf-8') as write_file:
    json.dump(person,write_file)
'''
#Deserializatoin

json_var ="""
{

    "Country": {
        "name": "INDIA",
        "Languages_spoken": [
            {
                "names": ["Hindi", "English", "Bengali", "Telugu"]
            }
        ]
    }
}
"""

var = json.loads(json_var)
print(var) 