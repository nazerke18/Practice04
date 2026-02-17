import json
json_str = '{"name":"Alice","age":25}'
parsed = json.loads(json_str)
print(parsed["name"])
