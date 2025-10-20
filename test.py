import time
import inspect
import types
import phonenumbers

# Filtrer et afficher uniquement les fonctions du module time
for name in dir(time):
    if isinstance(getattr(time, name), types.BuiltinFunctionType):
        print(name)






