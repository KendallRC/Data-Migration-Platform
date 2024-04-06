import spacy

nlp = spacy.load("en_core_web_sm")

with open('transformed/part-00000-8aab8e2a-3ce1-41c7-bc9b-588ca074d6de-c000.json', 'r') as file:
    text_data = file.read()

doc = nlp(text_data)

entities_array = [(ent.text, ent.label_) for ent in doc.ents]

print(entities_array)
