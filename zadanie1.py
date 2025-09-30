tabl_ist = []
tabl_ist_dvoi = []

def func(x, y, z):
    return int((not ((x) == (not z))) or ((not (not x and z)) or (y and z)))

def transformToChar(n):
    if n == 0:
        return "x"
    elif n == 1:
        return "y"
    elif n == 2:
        return "z"

for x in [0, 1]:
    for y in [0, 1]:
        for z in [0, 1]:
            f = func(x, y, z)
            tabl_ist.append([x, y, z, f])

def f_dvoi(x, y, z):
    # f*(x,y,z) = ¬f(¬x, ¬y, ¬z)
    not_x = 1 if x == 0 else 0
    not_y = 1 if y == 0 else 0
    not_z = 1 if z == 0 else 0
    return int(not((func(not_x, not_y, not_z))))  # ¬f(¬x, ¬y, ¬z)



tabl_dvoi = []
for x in [0,1]:
    for y in [0,1]:
        for z in [0,1]:
            f_dvoi_val = f_dvoi(x, y, z)
            tabl_dvoi.append([x, y, z, f_dvoi_val])

def print_table(tabl):
    for row in tabl:
        print(f"{row[0]} {row[1]} {row[2]} {row[3]}")

def checkFiction(tabl_ist):
    print("\nПроверка фиктивных переменных:")
    # Проверяем переменную X
    x_fictitious = True
    for row in tabl_ist:
        for other_row in tabl_ist:
            if row[1] == other_row[1] and row[2] == other_row[2] and row[0] != other_row[0]:
                if row[3] != other_row[3]:
                    x_fictitious = False
                    break
        if not x_fictitious:
            break
    print(f"Переменная X фиктивная: {x_fictitious}")

    # Проверяем переменную Y
    y_fictitious = True
    for row in tabl_ist:
        for other_row in tabl_ist:
            if row[0] == other_row[0] and row[2] == other_row[2] and row[1] != other_row[1]:
                if row[3] != other_row[3]:
                    y_fictitious = False
                    break
        if not y_fictitious:
            break
    print(f"Переменная Y фиктивная: {y_fictitious}")

    # Проверяем переменную Z
    z_fictitious = True
    for row in tabl_ist:
        for other_row in tabl_ist:
            if row[0] == other_row[0] and row[1] == other_row[1] and row[2] != other_row[2]:
                if row[3] != other_row[3]:
                    z_fictitious = False
                    break
        if not z_fictitious:
            break
    print(f"Переменная Z фиктивная: {z_fictitious}")


def sdnf(tabl_ist):
    print("\nПостроение СДНФ:")
    sdnf_terms = []

    for row in tabl_ist:
        if row[3] == 1:
            term_parts = []
            for i in range(3):
                var_name = transformToChar(i)
                if row[i] == 0:
                    term_parts.append(f"not({var_name})")
                else:
                    term_parts.append(var_name)

            conjunction = " and ".join(term_parts)
            sdnf_terms.append(f"({conjunction})")

    # Собираем дизъюнкцию
    if sdnf_terms:
        sdnf_formula = " or ".join(sdnf_terms)
        print(f"СДНФ: {sdnf_formula}")
    else:
        print("СДНФ: 0 (функция всегда ложна)")


def sknf(tabl_ist):
    print("\nПостроение СКНФ:")
    sknf_terms = []

    for row in tabl_ist:
        if row[3] == 0:  #Берем только строки где f = 0
            term_parts = []
            for i in range(3):
                var_name = transformToChar(i)
                if row[i] == 1:
                    term_parts.append(f"not({var_name})")
                else:
                    term_parts.append(var_name)

            # Собираем дизъюнкцию
            disjunction = " or ".join(term_parts)
            sknf_terms.append(f"({disjunction})")

    # Собираем конъюнкцию
    if sknf_terms:
        sknf_formula = " and ".join(sknf_terms)
        print(f"СКНФ: {sknf_formula}")
    else:
        print("СКНФ: 1 (функция всегда истинна)")



print("n 1.2")
print("Таблица истинности f(x,y,z):")
print("x y z f")
print_table(tabl_ist)
print("n 1.3")
checkFiction(tabl_ist)
print("n 1.4")
print("Таблица истинности f*(x,y,z):")
print("x y z f*")
print_table(tabl_dvoi)
sdnf(tabl_dvoi)
print("n 1.6")
sdnf(tabl_ist)
sknf(tabl_ist)

