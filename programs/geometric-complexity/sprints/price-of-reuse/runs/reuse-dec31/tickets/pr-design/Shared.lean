import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Identities for the shared current-stage payment and exact old block. -/
namespace SharedPositions

def loss (x u c z : ℝ) := c*(x-u)^2 + z*(x-u)

/-- Sum of the gated correction, with s_i summed to a-b. -/
theorem correction (a b u c z d m r : ℝ) :
    c*(r*d+(a-b)*a) + c*(r*d+(a-b)*b) +
      2*c*(r*m-(a-b)*u) + (r*c+(a-b)*z) =
      loss a u c z - loss b u c z + (2*d+2*m+1)*c*r := by
  unfold loss
  ring

theorem marked_cost (L c R d K M w : ℝ) (hL : 0 ≤ L)
    (hc : c ≤ 2*L) (hd : 0 ≤ d) (hK : 0 ≤ K)
    (hM : 4*(d*K+R) ≤ M) (hw : M*L/2 ≤ w) :
    0 ≤ w - (d*(K*c)+R*(2*L)) := by
  linarith [mul_le_mul_of_nonneg_right hM hL,
    mul_le_mul_of_nonneg_left hc (mul_nonneg hd hK)]

/-- In either strict case, one marked debit supplies both the repair and
the overcharge incurred in the common-mask correction. -/
theorem strict_case (a b f r d K c h w : ℝ) :
    f + (r+b-f) + (a-b+K*c*h) + (w-(d*K*c+r)) + K*c*(d-h) = w+a := by
  ring

theorem own_unit (scale : ℝ) (hs : 0 ≤ scale) :
    (1+scale)*((1 + scale*0)/(1+scale)) = 1 := by
  rw [mul_zero, add_zero, mul_div_cancel₀ _ (by linarith : 1+scale ≠ 0)]

theorem unchanged_old (a b c d scale : ℝ)
    (hb : b=a) (hc : c=a) (hd : d=a) :
    scale * (a-b-c+d) = 0 := by
  rw [hb,hc,hd]
  ring

#print axioms correction
#print axioms marked_cost
#print axioms strict_case
#print axioms own_unit
#print axioms unchanged_old
end SharedPositions
