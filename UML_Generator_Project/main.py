import re
from collections import defaultdict

def extract_classes_and_attributes(text):
    classes = set()
    attributes = defaultdict(list)
    relationships = []

    sentences = text.split('.')

    for sentence in sentences:
        words = sentence.strip().split()
        if len(words) >= 3:
            subject = words[0]
            verb = words[1]
            obj = words[2]

            classes.add(subject)

            if verb == "has":
                attributes[subject].append(obj)
            elif verb == "is" and len(words) > 3 and words[2] == "a":
                classes.add(words[3])
                relationships.append((subject, "inheritance", words[3]))
            else:
                classes.add(obj)
                relationships.append((subject, verb, obj))

    return classes, attributes, relationships


def generate_plantuml(classes, attributes, relationships):
    uml = "@startuml\n\n"

    for cls in classes:
        uml += f"class {cls}"
        if attributes[cls]:
            uml += " {\n"
            for attr in attributes[cls]:
                uml += f"   {attr}\n"
            uml += "}\n"
        else:
            uml += "\n"

    uml += "\n"

    for rel in relationships:
        if rel[1] == "inheritance":
            uml += f"{rel[0]} --|> {rel[2]}\n"
        else:
            uml += f"{rel[0]} --> {rel[2]} : {rel[1]}\n"

    uml += "\n@enduml"
    return uml


if __name__ == "__main__":
    print("Enter SRS Text:")
    text = input()

    classes, attributes, relationships = extract_classes_and_attributes(text)
    uml_output = generate_plantuml(classes, attributes, relationships)

    print("\nGenerated PlantUML Code:\n")
    print(uml_output)
    
    with open("diagram.puml", "w") as f:
     f.write(uml_output)

print("\nPlantUML code saved in diagram.puml file!")