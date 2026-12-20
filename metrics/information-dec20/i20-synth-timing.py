"""Exact checks for the biased AND and the flat binary path. Standard library."""
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import product


@dataclass(frozen=True)
class Field:
    """a + b sqrt(10). Coefficients only use rational arithmetic."""
    a: F
    b: F = F(0)

    def __add__(self, other):
        if not isinstance(other, Field):
            other = Field(other)
        return Field(self.a + other.a, self.b + other.b)

    __radd__ = __add__

    def __mul__(self, other):
        if not isinstance(other, Field):
            other = Field(other)
        return Field(self.a * other.a + 10 * self.b * other.b,
                     self.a * other.b + self.b * other.a)

    __rmul__ = __mul__

    def positive(self):
        if self.b >= 0:
            return self.a > 0 or self.a <= 0 and 10*self.b**2 > self.a**2
        return self.a > 0 and self.a**2 > 10*self.b**2


def det(rows):
    if not rows:
        return 1
    return sum((-1)**i * a * det([r[:i] + r[i+1:] for r in rows[1:]])
               for i, a in enumerate(rows[0]))


def strict_and():
    # Multiply scores by 27. Evaluate P at three equal phases.
    bits = list(product((0, 1), repeat=3))
    weights = {v: 2**sum(v) * (-1 if all(v) else 1) for v in bits}
    q = Field(2, 5)
    x = Field(F(-3, 4), F(1, 4))
    cos = [Field(1), x]
    for k in (2, 3):
        cos.append(2*x*cos[k-1] + (-1)*cos[k-2])
    real = {v: weights[v]*sum(weights[w]*cos[abs(sum(v)-sum(w))] for w in bits)
            for v in bits}  # Re(conj(P) w_v exp(i |v| theta))
    assert sum(real.values()) == q*q
    # Gradient wrt each angle vanishes (imaginary part divided by sin theta).
    sin = [Field(0), Field(1), 2*x, 4*x*x + (-1)]
    for i in range(4):
        grad = Field(0)
        for v, w in product(bits, repeat=2):
            k = sum(v) - sum(w)
            grad += (1, *v)[i]*weights[v]*weights[w]*(1 if k >= 0 else -1)*sin[abs(k)]
        assert grad == Field(0)
    # Leading minors of negative Hessian times positive q at aligned phase.
    h = [[sum(real[v]*(1, *v)[i]*(1, *v)[j] for v in bits)
          for j in range(4)] for i in range(4)]
    minors = [det([row[:k] for row in h[:k]]) for k in range(1, 5)]
    assert all(m.positive() for m in minors)
    assert (q*q + (-200)).positive() and (410 + (-1)*q*q).positive()
    t = F(45, 164)
    assert 16*(5+4*t) == 25*(5-4*t)  # equality for grouped Cauchy bound
    classical = max(abs(sum(weights[v]*(-1)**sum(a*b for a,b in zip(v,z))
                            for v in bits)) for z in bits)
    assert classical == 15
    print("27u = 2+5 sqrt(10), classical", classical, "grouped sqrt(410)")
    print("negative Hessian, scaled leading minors (a,b) for a+b sqrt(10):",
          [(str(m.a), str(m.b)) for m in minors])


def path():
    # w(s+t) over binary inputs. Retain w=0 and use X on the probe for w=1.
    for t in [F(1, 3), F(1, 5), F(1, 17), F(1, 101)]:
        a, b = (1-t*t)/(1+t*t), 2*t/(1+t*t)
        assert a*a+b*b == 1 and b*b < F(1,2)
        score = F(0)
        for w, s, r in product((0, 1), repeat=3):
            phase = (-1)**(s+r)
            response = 1 if w == 0 else 2*a*b*phase
            score += F(1,8)*phase**w*response
        assert score == F(1,2)+a*b
    print("flat path: four exact probes passed")


if __name__ == "__main__":
    strict_and()
    path()
