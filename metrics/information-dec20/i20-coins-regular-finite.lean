import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace FixedTilts

theorem prune {p beta lambda K : ℝ}
    (h : p * (beta*lambda) * lambda ≤ K*(beta*lambda)^2)
    (hb : 0 < beta) (hl : 0 < lambda) :
    p ≤ K*beta := by
  apply le_of_mul_le_mul_right _ (mul_pos hb (sq_pos_of_pos hl))
  linarith

theorem pool {reserve target m n step : ℝ}
    (mean : m*n*target/2 ≤ reserve)
    (hn : 0 ≤ m*n)
    (budget : step ≤ m*n*target/2)
    (target_pos : 0 < target) :
    0 ≤ reserve-step ∧ 0 ≤ reserve := by
  constructor
  · linarith
  · linarith [mul_nonneg hn target_pos.le]

/-- The normalized quadratic bound handles the radius range below the cutoff. -/
theorem small {cost L a c r : ℝ}
    (ha : 0 < a) (hc : 0 ≤ c)
    (lower : a*r^2 ≤ L) (upper : cost ≤ c*r^2) :
    cost ≤ (c/a)*L := by
  apply le_of_mul_le_mul_right _ ha
  rw [mul_right_comm (c/a), div_mul_cancel₀ _ ha.ne']
  linarith [mul_le_mul_of_nonneg_left lower hc,
    mul_le_mul_of_nonneg_right upper ha.le]

theorem combine {k L M good slack tot : ℝ}
    (hk : 0 < k) (hl : 0 ≤ L) (g : 0 ≤ good)
    (hm : M ≤ k*slack)
    (h : tot ≤ (k-1)*good*L + M*L) :
    tot/k ≤ (good+slack)*L := by
  apply (div_le_iff₀ hk).mpr
  linarith [mul_le_mul_of_nonneg_right hm hl, mul_nonneg g hl]

#print axioms prune
#print axioms pool
#print axioms small
#print axioms combine
end FixedTilts
