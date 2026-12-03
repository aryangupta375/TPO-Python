import json
json_var ="""{
    "Country": {
        "Name": "India",
        "Lang_Spoken":[
            {
                "Names":["Hindi","English","Marathi","Telgu"]
            }
        ]
    }
}
"""
var = json.loads(json_var)
print(var)