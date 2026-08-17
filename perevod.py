ENG = """qwertyuiop[]asdfghjkl;'zxcvbnm,."""
RUS = """йцукенгшщзхъфывапролджэячсмитьбю."""

def convert_layout(text, source, target):
    result = []

    for char in text:
        if char in source:
            index = source.index(char)
            result.append(target[index])

        elif char in source.upper():
            index = source.upper().index(char)
            result.append(target.upper()[index])

        else:
            result.append(char)

    return "".join(result)

def to_russian(text):
    return convert_layout(text, ENG, RUS)

def to_english(text):
    return convert_layout(text, RUS, ENG)