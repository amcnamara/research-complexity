import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace TripleDegrees

/-- A functional killing the four ordinary tight triples on two
opposite pairs. p and q are its two within-pair values. -/
theorem ordinary (a b c d p q : ℝ)
    (h1 : a+c = -p) (h2 : b+d = -p)
    (h3 : a+b = -q) (h4 : c+d = -q) :
    p = q ∧ a = d ∧ b = c ∧ a+p/2 = -(b+p/2) := by
  refine ⟨?_, ?_, ?_, ?_⟩ <;> linarith

/-- The two opposite choices of sign for a third literal imply
both the within-block and cross-block identities. -/
theorem signed (a d u v : ℝ)
    (h1 : a-d+u-v = 0) (h2 : a-d-u+v = 0) :
    d = a ∧ u = v := by
  constructor <;> linarith

/-- If the highest-order part cannot see a particular direction but
the whole function does, a lower coefficient must change. -/
theorem lower {ι : Type*} [Fintype ι] (U V : ι → ℝ) (base : ℝ)
    (h : base + ∑ i, U i ≠ base + ∑ i, V i) :
    ∃ i, U i ≠ V i := by
  by_contra! hn
  exact h (by rw [show U = V from funext hn])

/-- A small positive substitution retains the sign of a leading value.
All later coefficients together are bounded before substitution. -/
theorem sign (a r e K : ℝ) (he : 0 < e)
    (hk : |r| ≤ K) (h : e*K < a) : 0 < a + e*r := by
  have h' : -K ≤ r := (abs_le.mp hk).1
  linarith [mul_le_mul_of_nonneg_left h' he.le]

#print axioms ordinary
#print axioms signed
#print axioms lower
#print axioms sign
end TripleDegrees
