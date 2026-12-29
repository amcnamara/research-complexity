import Mathlib.Data.Nat.Basic
import Mathlib.Tactic.Ring

namespace Carry

/-- If a whole step removes g*u+1, the excess loss comes just after a multiple. -/
theorem drop (x g u r s : ℕ) (pos : 0 < g) (bound : r < g)
    (diff : x = g*s+r + (g*u+1)) :
    x/g - (g*s+r)/g = u + (if r+1 = g then 1 else 0) := by
  have left : (g*s+r)/g = s := by
    rw [Nat.add_comm, Nat.add_mul_div_left _ _ pos, Nat.div_eq_of_lt bound, zero_add]
  rw [left]
  have hx : x = r+1+g*(s+u) := by rw [diff]; ring
  rw [hx, Nat.add_mul_div_left _ _ pos]
  by_cases h : r+1 = g
  · rw [if_pos h, h, Nat.div_self pos]
    omega
  · rw [if_neg h, Nat.div_eq_of_lt (show r+1 < g by omega)]
    omega

theorem many (a b g : ℕ) : (a+b)/(2*g) ≤ max a b/g := by
  rw [← Nat.div_div_eq_div_mul]
  apply Nat.div_le_div_right
  omega

#print axioms drop
#print axioms many
end Carry
