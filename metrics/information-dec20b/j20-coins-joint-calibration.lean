import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace JointCalibration

/-- Two different shifted diagonals cannot tie at two distinct row indices. -/
theorem tie (k m a b : ℝ) (ha : a ≠ b) (hk : k-b ≠ 0) (hm : m-b ≠ 0)
    (same : (k-a)/(k-b) = (m-a)/(m-b)) : k = m := by
  have h : (k-m)*(a-b) = 0 := by
    field_simp at same
    linarith
  exact sub_eq_zero.mp ((mul_eq_zero.mp h).resolve_right (sub_ne_zero.mpr ha))

/-- Binomial-basis extrapolation at degree one, including coalesced amplitudes. -/
theorem extrapolate (k l a b : ℝ) :
    a + (k-l)*b = (1-l)*(a+k*b) + l*(a+(k-1)*b) := by ring

/-- Exact amplitude reduction for a repeated or distinct pair of nodes. -/
theorem reduceTwo (r x a b : ℝ) (hx : x = a ∨ x = b) :
    (r*x)^2 = (a+b)*r*(r*x) - a*b*r^2 := by
  rcases hx with h | h <;> rw [h] <;> ring

/-- Differentiated leading term can absorb all shorter shifts. -/
theorem absorb (m e u v : ℝ) (le : m ≤ e+m/2) (h : e ≤ u+v) :
    m ≤ 2*u+2*v := by linarith

/-- Conversion to a scaled derivative of the weighted Laplace transform. -/
theorem scaled (u n r v : ℝ) (d j : ℕ) :
    (u*n)^(d+j) * r^(d+1) * (r*v)^j =
      r*v^j*(u*(n*r))^(d+j) := by
  simp only [pow_add, pow_succ, mul_pow]
  ring

#print axioms tie
#print axioms extrapolate
#print axioms reduceTwo
#print axioms absorb
#print axioms scaled
end JointCalibration
