import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace LocalOrders

theorem wrapped {p q α β : ℝ}
    (hp : p ≤ 1) (hq : 0 ≤ q) (ha : 0 ≤ α) (hb : 0 ≤ β) :
    p-q ≤ α+(1-α)*p-(1-β)*q := by
  linarith [mul_nonneg ha (sub_nonneg.mpr hp), mul_nonneg hb hq]

/-- The price on the smaller domain may use a different size allowance. -/
theorem reducedWidth {P v W D t u gap : ℝ}
    (hv : 0 < v) (hP : v ≤ P) (hw : 0 ≤ W)
    (ht' : t ≤ 1) (hu : u ≤ t)
    (stars : v*t ≤ D)
    (weight : (1-t)*gap+v*t ≤ D)
    (reduced : W ≤ gap+(P+W)*u) :
    v/(P+W)*W*(1-t) ≤ D := by
  have hp : 0 < P+W := by linarith
  have t1 : (P+W)*u ≤ (P+W)*t := mul_le_mul_of_nonneg_left hu hp.le
  have t2 : W-(P+W)*t ≤ gap := by linarith
  have t3 : (1-t)*W - (P-v+W)*t ≤ D := by
    linarith [mul_le_mul_of_nonneg_left t2 (sub_nonneg.mpr ht'),
      mul_nonneg hp.le (sq_nonneg t)]
  rw [div_mul_eq_mul_div, div_mul_eq_mul_div]
  apply (div_le_iff₀ hp).mpr
  linarith [mul_le_mul_of_nonneg_left t3 hv.le,
    mul_le_mul_of_nonneg_left stars (show 0 ≤ P-v+W by linarith)]

#print axioms wrapped
#print axioms reducedWidth
end LocalOrders
