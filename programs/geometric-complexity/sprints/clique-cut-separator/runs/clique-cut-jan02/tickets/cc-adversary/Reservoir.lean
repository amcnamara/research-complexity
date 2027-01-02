import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Reservoir

/-- The difference of the two prices ignores the negative field. -/
theorem switches (p q r : ℝ) :
    (r + q - p) - (p + q) = r - 2*p := by ring

/-- Carry errors telescope in absolute sum. Here x is the current
    deviation from the top-digit price and y the next deviation. -/
theorem step (x y c e : ℝ) (h : y - 2*x = c - e) :
    2*|x| ≤ |y| + |c| + |e| := by
  rcases le_total x 0 with hx | hx
  · rw [abs_of_nonpos hx]
    linarith [neg_le_abs y, le_abs_self c, neg_le_abs e]
  · rw [abs_of_nonneg hx]
    linarith [le_abs_self y, neg_le_abs c, le_abs_self e]

/-- Summing the preceding step from the bottom to just below the top. -/
theorem collapse (total weight first : ℝ)
    (h : 2*total ≤ total - |first| + weight) : total ≤ weight := by
  linarith [abs_nonneg first]

/-- The common baseline pays the error even though its encoding is a
    corner. The resulting face inequality only involves pure slacks. -/
theorem translate (T L count α weight err tot gain : ℝ)
    (ht : 0 < T) (ha : 2*weight ≤ α) (he : -weight ≤ err)
    (h : α + (L*(tot - count*α) - gain)/T + err < 0) :
    (T/2 - count*L)*α + L*tot < gain := by
  have h' : (L*(tot - count*α) - gain)/T < -α/2 := by linarith
  have hh := (div_lt_iff₀ ht).mp h'
  linarith

/-- A single random choice per removed block, once enough groups
    simultaneously realize a maximizing discount. -/
theorem enough (rank colors weight good discount : ℝ)
    (hg : 2*rank*colors ≤ good) (hd : weight ≤ rank*colors*discount)
    (hp : 0 ≤ discount) :
    2*weight ≤ good * discount := by
  linarith [mul_le_mul_of_nonneg_right hg hp]

#print axioms switches
#print axioms step
#print axioms collapse
#print axioms translate
#print axioms enough
end Reservoir
