import sympy as sp

#Переменные
n = sp.symbols('n', integer=True)
A, B, C = sp.symbols('A B C')

#Параметры рекуррентного уравнения
a = sp.Rational(1,2)
b = sp.Integer(4)
c = sp.Integer(-2)

#Частное решение
A_p = sp.Rational(2,189)
B_p = sp.Rational(-440,11907)
f_p = (A_p*n + B_p) * 5**n

#Однородное решение (три различных корня)
f_h = A*(-2)**n + B*(sp.Rational(1,2))**n + C*2**n

#Полное решение
f_general = f_h + f_p

#Начальные условия
f0, f1, f2 = 1, 2, 3

#Подстановка условий -> уравнения
eq0 = sp.Eq(f_general.subs(n,0), f0)
eq1 = sp.Eq(f_general.subs(n,1), f1)
eq2 = sp.Eq(f_general.subs(n,2), f2)

print("Система уравнений для A, B, C:")
print(eq0)
print(eq1)
print(eq2)

#Решаем систему
sol = sp.solve([eq0, eq1, eq2], (A, B, C), dict=True)[0]
sol = {k: sp.simplify(v) for k, v in sol.items()}

print("\nРешение системы:")
print("A =", sol[A])
print("B =", sol[B])
print("C =", sol[C])

#Подставляем обратно в общую формулу
f_closed = sp.simplify(f_general.subs(sol))
print("\nЗакрытая формула f(n):")
print(f_closed)

#=============================
# Проверка первых 4 членов
#=============================

# 1 способ: рекуррентное вычисление
f_rec = [f0, f1, f2]
for i in range(3, 4):  # до f(3)
    f_next = a*f_rec[i-1] + b*f_rec[i-2] + c*f_rec[i-3]
    f_rec.append(sp.simplify(f_next))

print("Первые 4 члена (рекуррентно):")
for i, val in enumerate(f_rec):
    print(f"f({i}) = {val}")

# 2 способ: по закрытой формуле
f_formula = [sp.simplify(f_closed.subs(n,i)) for i in range(4)]

print("\nПервые 4 члена (по формуле):")
for i, val in enumerate(f_formula):
    print(f"f({i}) = {val}")