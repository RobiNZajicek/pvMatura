def validuj_skore(text:str)-> int:
    text = text.strip()
    if not text.isdigit():
        raise ValueError('cele nezaporne cislo')
    hodnota = int(text)
    if hodnota > 1_000_000:
        raise ValueError('mimo rozsah')
    return hodnota

print(validuj_skore('  23213 '))