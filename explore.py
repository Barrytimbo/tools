import inspect
import json
import phonenumbers   # ⬅️ tu peux remplacer par n’importe quel module

def analyser_module(module):
    data = {"Fonctions": [], "Classes": [], "Sous-modules": [], "Variables/Constantes": [], "Internes": []}

    for name, obj in inspect.getmembers(module):
        if inspect.isfunction(obj):
            data["Fonctions"].append(name)
        elif inspect.isclass(obj):
            data["Classes"].append(name)
        elif inspect.ismodule(obj):
            data["Sous-modules"].append(name)
        elif name.startswith("__"):
            data["Internes"].append(name)
        else:
            data["Variables/Constantes"].append(name)

    # Affichage lisible en JSON indenté
    print(json.dumps(data, indent=4, ensure_ascii=False))


# Exemple d’utilisation
analyser_module(phonenumbers)

print(f"analyser module {analyser_module}")
