import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace PurificationTail

-- The exact identities are tested on the target vector. Only the
-- cross term and the invisible expectation pay for the approximant.
theorem gap (l r x y e a : ℝ)
    (hl : l + x ≤ 1 - a) (hr : r + y ≤ 1 - a)
    (hx : -16 * e ≤ x) (hy : -16 * e ≤ y)
    (hpair : 2 * (1 - 4 * e) ≤ l + r) (small : 64 * e ≤ a)
    (pos : 0 < a) : False := by
  linarith

theorem perturb (e t s : ℝ) (he : 0 ≤ e) (cap : e ≤ 1/3)
    (ht : t ≤ e + (2 + s) * (3*e)) (hs : s ≤ 2 + 3*e) :
    t ≤ 16*e := by
  nlinarith [mul_nonneg he (sub_nonneg.mpr cap),
    mul_nonneg he (sub_nonneg.mpr hs)]

theorem tail (c z : ℝ)
    (hc2 : c^2 ≤ 1 - z) : c ≤ 1 - z/2 := by
  nlinarith [sq_nonneg (1-c)]

#print axioms gap
#print axioms perturb
#print axioms tail
end PurificationTail
