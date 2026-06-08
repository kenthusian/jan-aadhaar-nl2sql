from rapidfuzz import process, fuzz

choices = ["agarwal", "rajput", "brahmin", "jat", "mina"]
print(process.extractOne("aggarwal", choices, scorer=fuzz.WRatio))
print(process.extractOne("rajpoot", choices, scorer=fuzz.WRatio))
