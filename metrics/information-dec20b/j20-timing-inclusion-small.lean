import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace SideGap

/-- Comparison of the Pinsker output bound and the input chi-square cap.
    The scale for both inequalities is natural logs. -/
theorem coefficient (raw leak a q v : ℝ)
    (bound : raw * (a*(1-a)) ≤ (q-a)^2)
    (pinsker : 2*((q-a)*v)^2 ≤ leak) :
    2*a*(1-a)*v^2 * raw ≤ leak := by
  linarith [mul_le_mul_of_nonneg_right bound (sq_nonneg v)]

/-- The original information pays for the selected conditional bill and
    for the original marginal bill. No selected side bill is needed. -/
theorem separate (total cond side selected marg β κ base overhead : ℝ)
    (id : total = cond + side)
    (lift : β * selected ≤ cond + overhead)
    (charge : κ * marg ≤ side + overhead)
    (pins : β * base ≤ marg + overhead)
    (hk : 0 ≤ κ) :
    β * (selected + κ * base) ≤ total + (2 + κ) * overhead := by
  linarith [mul_le_mul_of_nonneg_left pins hk]

/-- Interpolation forces a positive margin over the independent lower
    bound if no common signal fits its neighborhood. -/
theorem margin (r b h t : ℝ) (ht : 0 < t)
    (fails : b+h ≤ r + (1/t-1)*(r-b)) :
    b+t*h ≤ r := by
  have e : (r + (1/t-1)*(r-b))*t = b*t + (r-b) := by
    rw [mul_comm (1/t-1), add_mul, mul_assoc, sub_mul (1/t) 1, div_mul_cancel₀ _ ht.ne']
    ring
  linarith [mul_le_mul_of_nonneg_right fails ht.le]

/-- A single randomized rule is not required to work outside its
    own open neighborhood. -/
theorem lottery (N good bad : ℝ) (hn : 0 < N)
    (hb : 0 ≤ bad) :
    good / N ≤ (good+bad)/N := by
  exact div_le_div_of_nonneg_right (le_add_of_nonneg_right hb) hn.le

#print axioms coefficient
#print axioms separate
#print axioms margin
#print axioms lottery
end SideGap
