import json
data = {"test":123}
with open("output.json","w") as f:
    json.dump(data,f,indent=4)
