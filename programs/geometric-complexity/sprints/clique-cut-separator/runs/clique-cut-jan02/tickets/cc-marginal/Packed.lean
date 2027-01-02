import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace PackedCuts

/-- Feasibility of the two singleton corrections when the digit is off and on. -/
theorem singleton_room (a lo selected : ℝ)
    (ha : 0 ≤ a) (hg : 2*lo ≤ a-1) (hs : 0 ≤ selected) (ht : selected ≤ lo) :
    -(a*a+a) ≤ -a*a+a+2*a*selected ∧ -a*a+a+2*a*selected ≤ 0 ∧
    0 ≤ a*a+a+2*a*(selected-lo) ∧ a*a+a+2*a*(selected-lo) ≤ a*a+a := by
  have lower := mul_le_mul_of_nonneg_left ht ha
  have cap := mul_le_mul_of_nonneg_left hg ha
  have pos := mul_nonneg ha hs
  have sq := sq_nonneg a
  constructor
  · linarith
  constructor
  · linarith
  constructor <;> linarith

/-- Pairs charge the higher digit. Together with the singleton
    correction they give the specified effective linear coefficient. -/
theorem higher_digit (a lo selected bit hi : ℝ) :
    2*a*(hi+bit*lo) + ((2*bit-1)*a*a+a+2*a*(selected-bit*lo)) =
    (2*(hi+bit*a+selected)+1)*a-a*a := by ring

theorem anchor_loss (t s squares : ℝ) :
    t*(t+1) - ((2*t+1)*s-squares) + (s*s-squares) =
    (t-s)*(t-s+1) := by ring

theorem displacement (t e : ℝ) (he : 0 < e) (hu : e < 1) :
    (t-e-t)*(t-e-t+1) < 0 := by
  have H := mul_neg_of_neg_of_pos (neg_neg_of_pos he) (sub_pos.mpr hu)
  convert H using 1
  ring

/-- A convex correction cannot conceal a large negative value. -/
theorem rounded_loss {v w B e τ : ℝ} (hv : v < -e) (hw : w ≤ B)
    (hτ : 0 < τ) (hu : τ < 1) (hc : τ * (B + e) ≤ e) :
    (1-τ)*v + τ*w < 0 := by
  linarith [mul_lt_mul_of_pos_left hv (sub_pos.mpr hu),
    mul_le_mul_of_nonneg_left hw hτ.le]

/-- A monic quadratic cannot be small at three separated codes. -/
theorem at_most_two (a b c l u : ℝ)
    (hab : 1 ≤ b-a) (hbc : 1 ≤ c-b)
    (ha : a^2+l*a+u ≤ 1/4) (hb : -(1/4) ≤ b^2+l*b+u)
    (hc : c^2+l*c+u ≤ 1/4) : False := by
  have hp : 0 < c-a := by linarith
  have hprod : 1 ≤ (b-a)*(c-b) := one_le_mul_of_one_le_of_one_le hab hbc
  linarith [mul_le_mul_of_nonneg_left ha (show 0 ≤ c-b by linarith),
    mul_le_mul_of_nonneg_left hc (show 0 ≤ b-a by linarith),
    mul_le_mul_of_nonneg_left hb hp.le, mul_le_mul_of_nonneg_left hprod hp.le]

theorem reflection (t T : ℝ) :
    t*(t+1)+(T-2*t)*(T+1) = (T-t)*(T-t+1) := by ring

#print axioms singleton_room
#print axioms higher_digit
#print axioms anchor_loss
#print axioms displacement
#print axioms rounded_loss
#print axioms at_most_two
#print axioms reflection
end PackedCuts
