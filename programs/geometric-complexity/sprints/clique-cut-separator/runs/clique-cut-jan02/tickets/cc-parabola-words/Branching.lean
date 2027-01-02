import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace TripleBranching

/-- The margin survives the exceptional words even at the full cap. -/
theorem clipped (b C k : ℝ) (hb : 0 ≤ b)
    (h : b * (1/4 - 11/10*(3/4*(1/4 + 1/1000) + 1/1000)) ≤ C*k) :
    b ≤ 25*C*k := by
  linarith

/-- A marker, a geometric tail and the last perturbation. -/
theorem tail (a z : ℝ) (ha : 0 ≤ a) (ha' : a ≤ (1/100000 : ℝ)/(1-1/100000))
    (hz : 0 ≤ z) (hz' : z ≤ 1/100000) :
    1/10000 ≤ 1/10000 + a + z ∧ 1/10000 + a + z < 1/1000 := by
  constructor <;> linarith

/-- Even the largest mixed loss at a later stage lies below the
smallest mixed loss at this stage. -/
theorem separate (u v a b : ℝ) (hu : 0 < u) (hv : v ≤ u / 100000)
    (ha : u / 10000 ≤ a) (hb : b ≤ v / 1000) : b < a := by
  linarith

/-- Self-arrows imply the last constant in the greedy size estimate. -/
theorem extraction (N p h : ℝ) (hp : 0 < p) (hn : 1 ≤ p*N)
    (hsize : N ≤ h*(1+2*p*N)) : 1/(3*p) ≤ h := by
  have hn' : 0 < N := pos_of_mul_pos_right (by linarith : 0 < p*N) hp.le
  have hh : 0 ≤ h := by
    by_contra! hh
    linarith [mul_neg_of_neg_of_pos hh (by linarith : 0 < 1+2*p*N)]
  apply (div_le_iff₀ (by linarith : 0 < 3*p)).mpr
  apply le_of_mul_le_mul_right _ hn'
  linarith [mul_le_mul_of_nonneg_left hn hh]

#print axioms clipped
#print axioms tail
#print axioms separate
#print axioms extraction
end TripleBranching
