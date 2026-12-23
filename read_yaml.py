import yaml

with open("config.yaml") as file:
    config = yaml.safe_load(file)

print(config["project"]["name"])
print(config["developer"]["languages"])
print(config["database"]["port"])

for step in config["pipeline"]:
    print(step["name"])
    print(step["run"])
