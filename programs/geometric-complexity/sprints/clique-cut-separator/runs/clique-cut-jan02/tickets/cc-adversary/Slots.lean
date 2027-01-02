import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Slots

/-- A constant addition by a multiple of the top digit can use only
    higher positive bits and the unused negative top bit. -/
theorem padding (p n a z top : ℝ) :
    (p+(a+z)*top) - (n+z*top) = p-n+a*top := by ring

/-- One term of an oriented basis expansion. -/
theorem pay (x y : ℝ) (h : -1 ≤ x ∧ x ≤ 1) :
    x*y ≤ if 0 ≤ x then max y 0 else max (-y) 0 := by
  split
  · rename_i hx
    exact le_trans (mul_le_mul_of_nonneg_left (le_max_left y 0) hx)
      (mul_le_of_le_one_left (le_max_right _ _) h.2)
  · rename_i hx
    rw [← neg_mul_neg x y]
    exact le_trans (mul_le_mul_of_nonneg_left (le_max_left (-y) 0) (by linarith))
      (mul_le_of_le_one_left (le_max_right _ _) (by linarith [h.1]))

/-- With a fixed marker the extra mask meets a row either once or twice. -/
theorem tight (x : ℝ) (h : x = 0 ∨ x = 1) :
    (1+x-1)*(1+x-2)/2 = 0 := by rcases h with rfl | rfl <;> norm_num

/-- Translate off a common tight column with the compensated singleton
    frequencies already installed. -/
theorem anchored (T L count s₀ weight err tot gain : ℝ)
    (ht : 0 < T) (hs : 2*weight ≤ s₀) (he : -weight ≤ err)
    (h : ((T-count*L)*s₀ + L*tot - gain)/T + err < 0) :
    (T/2-count*L)*s₀ + L*tot < gain := by
  have h' : ((T-count*L)*s₀ + L*tot - gain)/T < s₀/2 := by linarith
  have hh := (div_lt_iff₀ ht).mp h'
  linarith

#print axioms padding
#print axioms pay
#print axioms tight
#print axioms anchored
end Slots
