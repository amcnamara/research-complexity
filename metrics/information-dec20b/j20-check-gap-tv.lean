import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace GapCheck

/-- If the total displacement is strictly below the slot spacing then any
successive shifted boundaries and the two original boundaries stay separated
across slots. Also applies to an end blank. -/
theorem strips (L b x y : ℝ) (h : |x| + |y| < L) :
    max b (b+x) < min (b+L) (b+L+y) := by
  have u := le_abs_self x
  have v := neg_le_abs y
  have ux := abs_nonneg x
  have vy := abs_nonneg y
  exact max_lt (lt_min (by linarith) (by linarith)) (lt_min (by linarith) (by linarith))

/-- Base geometric estimate for at least two stretches, after summing
blank run costs. The induction step needs no topology or infinite sum. -/
theorem tail (a n b : ℝ) (ha : 0 ≤ a) (hn : 0 ≤ n)
    (hs : 12*a*n ≤ 1/2) (hb : b ≤ 576*a^2*n) :
    2*(12*a)^2*n + (12*a*n)*b ≤ 576*a^2*n := by
  have h1 := mul_le_mul_of_nonneg_left hb (mul_nonneg (mul_nonneg (by norm_num : (0:ℝ) ≤ 12) ha) hn)
  have h2 := mul_le_mul_of_nonneg_right hs
      (mul_nonneg (mul_nonneg (by norm_num : (0:ℝ) ≤ 576) (sq_nonneg a)) hn)
  linarith only [h1,h2]

/-- Among normalized two-cell proposal roots, allowing arbitrary mass on
the event cannot eliminate its conditional affinity deficit. -/
theorem charge (r s u v t e p : ℝ)
    (h : r^2+s^2=1) (k : u^2+v^2=1) (g : t^2+e^2 ≤ 1) (m : p ≤ r^2) :
    (r*t*u+s*v)^2 ≤ 1-p*e^2 := by
  calc
    _ = ((r*t)^2+s^2)*(u^2+v^2) - (r*t*v-s*u)^2 := by ring
    _ ≤ (r*t)^2+s^2 := by rw [k]; linarith only [sq_nonneg (r*t*v-s*u)]
    _ ≤ _ := by nlinarith only [h, mul_le_mul_of_nonneg_left g (sq_nonneg r),
      mul_le_mul_of_nonneg_right m (sq_nonneg e)]

#print axioms strips
#print axioms tail
#print axioms charge
end GapCheck
