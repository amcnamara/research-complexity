import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace PurificationCheck

def norm2 (x y : ℝ) : ℝ := x^2 + y^2

/-- Frobenius squared distance of a planar Gram matrix from k I. -/
theorem lower (x y a b c d k : ℝ) :
    k^2 ≤ (norm2 x y-k)^2 + (norm2 a b-k)^2 + (norm2 c d-k)^2 +
      2*((x*a+y*b)^2 + (x*c+y*d)^2 + (a*c+b*d)^2) := by
  unfold norm2
  nlinarith only [sq_nonneg (x^2+a^2+c^2-y^2-b^2-d^2),
    sq_nonneg (x*y+a*b+c*d), sq_nonneg (x^2+a^2+c^2+y^2+b^2+d^2-2*k)]

theorem pair (p q u : ℝ) :
    2*u^2 ≤ 4*((p+q)/2+u)^2 + 2*(p^2+q^2) := by
  nlinarith only [sq_nonneg (p+q+u), sq_nonneg (p-q)]

/-- The six tests fail by a fixed amount for every choice of three phases. -/
theorem six (x y a b c d k : ℝ) :
    k^2 ≤ 5*((norm2 x y-k)^2 + (norm2 a b-k)^2 + (norm2 c d-k)^2 +
      (norm2 (x+a) (y+b)/2-k)^2 + (norm2 (x+c) (y+d)/2-k)^2 +
      (norm2 (a+c) (b+d)/2-k)^2) := by
  have h := lower x y a b c d k
  have h1 := pair (norm2 x y-k) (norm2 a b-k) (x*a+y*b)
  have h2 := pair (norm2 x y-k) (norm2 c d-k) (x*c+y*d)
  have h3 := pair (norm2 a b-k) (norm2 c d-k) (a*c+b*d)
  unfold norm2 at *
  linarith only [h, h1, h2, h3, sq_nonneg (((x+a)^2+(y+b)^2)/2-k),
    sq_nonneg (((x+c)^2+(y+d)^2)/2-k), sq_nonneg (((a+c)^2+(b+d)^2)/2-k)]

#print axioms lower
#print axioms pair
#print axioms six

end PurificationCheck
