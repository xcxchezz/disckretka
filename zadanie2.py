import numpy as np
from sympy import symbols, Eq, solve, expand, collect, Rational, Integer

# Коэффициенты многочлена q^3 - 1/2 q^2 - 4q + 2
coeffs = [1, -0.5, -4, 2]

# Корни уравнения
roots = np.roots(coeffs)

print("Корни уравнения 1:")
for r in roots:
    print(round(r,5))
# переменные
n, A, B = symbols('n A B')
a = Rational(1,2)
b = Integer(4)
c = Integer(-2)

# пробная форма частного решения
f = (A*n + B) * 5**n

# подстановка в рекуррентное уравнение (левая часть - правая часть)
lhs = expand(f.subs(n, n+3) - a*f.subs(n, n+2) - b*f.subs(n, n+1) - c*f)
d = n * 5**n

# делим на 5^n
expr = expand((lhs - d) / 5**n)

# собираем по n и составляем систему
coef_n = expr.coeff(n, 1)
coef_0 = expr.subs(n, 0)

sol = solve([Eq(coef_n, 0), Eq(coef_0, 0)], (A, B))
print(sol)

# подставляем решение
A_val, B_val = sol[A], sol[B]
f_p = (A_val*n + B_val) * 5**n
print("Частное решение f_p(n) =", f_p)