"""Check the three coefficient bounds and the disk inclusion using integers."""
from math import comb

def mul(a, b):
    x, y = a
    u, v = b
    return x*u-y*v, x*v+y*u

def power(a, n):
    p = (1, 0)
    for _ in range(n):
        p = mul(p, a)
    return p

# Expand F in z before translating it. For each j the term is
# binom(41,j) z^j (1+z)^(4j).
f = [0]*206
for j in range(42):
    for k in range(4*j+1):
        f[j+k] += comb(41, j)*comb(4*j, k)
for k in range(5):
    f[k] += 41*comb(4, k)
f[0] += 164
if (f[0], f[1], f[-1]) != (206, 205, 1):
    raise ArithmeticError("subtree counts")

# Coefficient of h^k in 1000^205 F((c+h)/1000).
c = (-539, 496)
powers = [power(c, n) for n in range(206)]
a = []
for k in range(206):
    x = y = 0
    for j in range(k, 206):
        m = f[j]*comb(j, k)*1000**(205-j)
        u, v = powers[j-k]
        x += m*u
        y += m*v
    a.append((abs(x), abs(y)))
scale = 1000**205
tail = sum(2**k*sum(a[k]) for k in range(2, 206))
bounds = ((1000*sum(a[0])+scale-1)//scale, 1000*max(a[1])//scale,
          (1000*tail+scale-1)//scale)
print("Outward integer bounds in thousandths (constant, linear, tail)", bounds)
u, v, w = bounds
if not (u <= 2537 and v >= 5225 and w <= 425 and u+w < v):
    raise ArithmeticError("coefficient inequalities")
if not (c[0]+500)**2+c[1]**2 < 498**2:
    raise ArithmeticError("disk containment")
print("All 206 coefficients included. Linear dominance and disk containment hold.")
