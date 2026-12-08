"""
Отображение единовременно 25 строк.
Файл размером не более 1 МБ.
"""

text2 = """
Привет, мир! Как дела? Что нового? 091 Привет, мир! Как дела? Что нового? 091Привет, мир! Как дела? Что нового? 091Привет, мир! Как дела? Что нового? 091

Как дела? Что нового? Привет, мир! 1211 Как дела? Что нового? Привет, мир! 1211Как дела? Что нового? Привет, мир! 1211Как дела? Что нового? Привет, мир! 1211

Что нового? Привет, мир! Как дела? 33212 Что нового? Привет, мир! Как дела? 33212Что нового? Привет, мир! Как дела? 33212Что нового? Привет, мир! Как дела? 33212

Привет, мир! Как дела? Что нового? 091 Привет, мир! Как дела? Что нового? 091Привет, мир! Как дела? Что нового? 091Привет, мир! Как дела? Что нового? 091

Как дела? Что нового? Привет, мир! 1211 Как дела? Что нового? Привет, мир! 1211Как дела? Что нового? Привет, мир! 1211Как дела? Что нового? Привет, мир! 1211

Что нового? Привет, мир! Как дела? 33212 Что нового? Привет, мир! Как дела? 33212Что нового? Привет, мир! Как дела? 33212Что нового? Привет, мир! Как дела? 33212
"""

text_length     = len(text2)
text_words      = len(text2.split(" "))
text_lines_req  = text_length // 100 + 1
print(text_length, text_words, text_lines_req)

slicer_a = 0
slicer_b = 100

#   имя_функции (параметры функции - переменная: тип данных)
def replace_symb(s: str, symb1: str, symb2: str):
    #   при вызове вернуть результат МЕТОДА строки replace() 
    return s.replace(symb1, symb2) 

def find_symb(s: str, symb: str, start: int = 0, end: int = None):
    return s.find(symb, start, end)

def count_symb(s: str, symb: str):
    return s.count(symb)

def index_symb(s: str, symb: str):
    return s.index(symb)

#   здесь используется аргумент по умолчанию - " ". Если при вызове функции аргумента 
#   не поступило, будет использован " ".
def split_text(s: str, sep: str = " "):
    return s.split(sep)

#   вызов самописной функции по имени - передаём АРГУМЕНТЫ, функция возвращает результат
#print(count_symb(text2, " "))

#text2 = replace_symb(text2, "\n", "💩")
#print(text2)

def find_all_symb(s: str, symb: str):
    index_list = []
    t = count_symb(s, symb)
    slicer_a = 0

    for i in range(t):
        index = find_symb(s, symb, slicer_a)
        index_list.append(index)  
        slicer_a = index + 1

    return index_list
    
def output(a: int, b: int):
    for i in range(text_lines_req):
        
        s = str(i) + "." + text2[a: b].strip()
        a += 100
        b += 100
        print(s)

print(find_all_symb("01234012341010", "0"))