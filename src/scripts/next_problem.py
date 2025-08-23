import json
import pathlib

from jinja2 import Environment, FileSystemLoader


env = Environment(loader=FileSystemLoader("templates"))
jsonpath = pathlib.Path(__file__).parent / "problems.json"


def new_class():
    template = env.get_template("class_template.jinja")

    data = {"class_name": "Person", "fields": ["name", "age", "email"]}

    output_code = template.render(**data)

    with open("person.py", "w") as f:
        f.write(output_code)

    print("Generated code:\n", output_code)


def main():
    data = json.loads(jsonpath.read_text()).get("loaded", [])

    # TODO: scrap a new problem from the website
