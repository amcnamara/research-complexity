import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace ActiveRank

/-- Local exchange before multiplying by the Lipschitz cutoff in (35).
P is the original split mass and k is the exact next-mass ratio. -/
theorem exchange (P k d a e b : ℝ) (hp : 0 ≤ P) (ha : 0 ≤ a) (he : 0 ≤ e)
    (hd : 0 ≤ d) (lo : 1 + d ≤ k) (hi : k ≤ 2) (shift : a - e ≤ b) :
    P * ((1 + d) * a) ≤ P * k * b + 2 * P * e := by
  have hn : 0 ≤ k := by linarith
  have tmp : (1 + d) * a ≤ k * b + 2 * e := by
    linarith only [mul_le_mul_of_nonneg_right lo ha, mul_le_mul_of_nonneg_right hi he,
      mul_le_mul_of_nonneg_left shift hn]
  linarith only [mul_le_mul_of_nonneg_left tmp hp]

/-- Limiting sphere and signs in (33)-(34) imply the squared bound and
the orientation of the displacement in (31). -/
theorem cone (g y z I : ℝ) (hg : 0 < g) (cost : g*y^2 + z^2 = 2*I)
    (left : 0 ≤ g*y+z) (right : 0 ≤ g*y-z) :
    0 ≤ y ∧ 2*I ≤ g*(1+g)*y^2 := by
  constructor
  · exact nonneg_of_mul_nonneg_right (by linarith : 0 ≤ g*y) hg
  · linarith only [cost, mul_nonneg left right]

/-- The derivative inequality for one contributing count gives (39). -/
theorem contributing (g d H I : ℝ) (cost : I = H + g*d^2/2)
    (ineq : 2*I ≤ g*(1+g)*d^2) : H ≤ g^2*d^2/2 := by
  linarith only [cost, ineq]

/-- At the selected displacement the lower bound on all active costs
and the upper bound from one count suffice, regardless of dominance. -/
theorem single (g u a H : ℝ) (hg : 0 < g) (station : g*u = (1+g)*a)
    (ineq : g*u^2 ≤ 2*(1+g)*(H + g*(u-a)^2/2)) : a^2/2 ≤ H := by
  apply le_of_mul_le_mul_left _ (show 0 < 1+g by linarith)
  have hsq : (g*u-(1+g)*a)^2 = 0 := by rw [station, sub_self]; norm_num
  linarith only [ineq, hsq]

/-- At and beyond the chosen switch the second branch fails the slope
test. This checks the two switch costs relative to the truncation. -/
theorem switches (g : ℝ) (hg : 3/2 ≤ g) :
    (4*(53/100)/3)*(1+1/(2*g)) < 1 ∧ (1 : ℝ) < 2*(53/100) := by
  constructor
  · have pos : 0 < g := by linarith
    field_simp
    rw [div_lt_iff₀ (show 0 < 100*3*(2*g) by linarith)]
    linarith
  · norm_num

#print axioms exchange
#print axioms cone
#print axioms contributing
#print axioms single
#print axioms switches

end ActiveRank
