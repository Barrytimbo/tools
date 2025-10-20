import inspect
import ast
import importlib
import sys
import types

def analyser_module(module_name):
    # Import du module à analyser
    module = importlib.import_module(module_name)
    print(f"\n--- Analyse complète du module : {module_name} ---\n")

    # 1️⃣ Fonctions
    fonctions = [name for name, obj in inspect.getmembers(module, inspect.isfunction)]
    
    # 2️⃣ Classes
    classes = [name for name, obj in inspect.getmembers(module, inspect.isclass)]
    
    # 3️⃣ Sous-modules (si package)
    sous_modules = [name for name, obj in inspect.getmembers(module, inspect.ismodule)]
    
    # 4️⃣ Variables / constantes (ni fonction, ni classe, ni module, ni interne)
    variables = [
        name for name, obj in inspect.getmembers(module)
        if not (inspect.isfunction(obj) or inspect.isclass(obj) or inspect.ismodule(obj) or name.startswith("__"))
    ]
    
    # 5️⃣ Attributs spéciaux internes
    internes = [name for name in dir(module) if name.startswith("__")]
    
    # 6️⃣ Imports (détecte les modules importés)
    imports = []
    try:
        with open(module.__file__, "r", encoding="utf-8") as f:
            tree = ast.parse(f.read())
            for node in ast.walk(tree):
                if isinstance(node, ast.Import):
                    for n in node.names:
                        imports.append(n.name)
                elif isinstance(node, ast.ImportFrom):
                    imports.append(node.module)
    except Exception:
        imports = ["Impossible de lire le fichier source pour détecter les imports"]
    
    # 7️⃣ Code exécutable
    # On suppose que c'est le code en dehors de fonctions/classes/imports
    executable_code = []
    try:
        with open(module.__file__, "r", encoding="utf-8") as f:
            lines = f.readlines()
            for line in lines:
                stripped = line.strip()
                if stripped and not stripped.startswith(("def ", "class ", "import", "from ")):
                    executable_code.append(stripped)
    except Exception:
        executable_code = ["Impossible de lire le fichier source pour détecter le code exécutable"]

    # 🔹 Affichage
    print("📌 Fonctions :", fonctions)
    print("📌 Classes :", classes)
    print("📌 Variables / constantes :", variables)
    print("📌 Sous-modules :", sous_modules)
    print("📌 Imports :", imports)
    print("📌 Code exécutable :", executable_code[:10], "...")  # montre seulement 10 premières lignes
    print("📌 Attributs internes :", internes)


# Exemple d’utilisation
module_input = input("Entrez le nom du module à analyser (ex: phonenumbers) : ")
analyser_module(module_input)
