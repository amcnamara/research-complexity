import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace CheckProfileCode

-- weight = reach * proposal * acceptance. No positive floor on acceptance.
theorem direct (reach mass a err tail h u : ℝ) (hr : 0 ≤ reach)
    (hr' : reach ≤ 5) (hm : 0 ≤ mass) (hh : 0 ≤ h + u)
    (he : a*err ≤ h) (ht : a*tail ≤ u) :
    reach * mass * a * (err+tail) ≤ 5 * mass * (h+u) := by
  have ha : a*(err+tail) ≤ h+u := by linarith
  calc
    _ = reach * mass * (a*(err+tail)) := by ring
    _ ≤ reach * mass * (h+u) := mul_le_mul_of_nonneg_left ha (mul_nonneg hr hm)
    _ ≤ _ := mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_right hr' hm) hh

theorem normPaid (p q a b : ℝ) (hb : 0 ≤ b)
    (hq : q ≤ p) :
    q*(b-a) ≤ p*b-q*a := by
  linarith only [mul_le_mul_of_nonneg_right hq hb]

-- score difference after removing the pinned contribution.
theorem odds (p z v β : ℝ) :
    -β*(p+v-z)^2/2 - (-β*(p-v-z)^2/2) = 2*β*v*(z-p) := by ring

theorem shiftLaw (x y p q c : ℝ) (hp : 0 < p) (hq : 0 < q) (hc : 0 < c) :
    (p*q/c)*(x/p)*(y/q) = x*y/c := by
  field_simp
  ring

#print axioms direct
#print axioms normPaid
#print axioms odds
#print axioms shiftLaw
end CheckProfileCode
