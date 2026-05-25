stringos = 'jdi na sever'
slova = stringos.split()
print(slova)

#regex 
import re 
# stringos = 'jdi na sever'
# email = input('Zadej email: ')
# pattern = '[a-zA-Z0-9]+@[a-zA-Z]+\.(com|edu|net)'
# if (re.search(pattern,email)):
#     print('Email je validní')
# else:
#         print('Email není validní')

cislo = input('zadej cislo')

patternProCislo = '^(\+420\S?)?[0-9]{3}\s?[0-9]{3}\s?[0-9]{3}$'
if (re.search(patternProCislo,cislo)):
    print('Cislo je validní')
else:    print('Cislo není validní')    

heslo = input('Zadej heslo: ')
patternProHeslo = s