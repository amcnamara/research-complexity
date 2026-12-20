import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace WeightedMaskCheck

/-- After taking independent conditional marginals of two sides of a
split pair with fixed parity, the violation probability is at most half. -/
theorem recouple (p : ℝ) :
    p * (1-p) + (1-p) * p ≤ 1/2 := by nlinarith only [sq_nonneg (2*p-1)]

/-- On the difference mask, the parity discrepancy in either replica
agrees, even off the legal support. -/
theorem mask (a b u v j : Bool) :
    (((a ^^ u) ^^ (b ^^ v)) ^^ (j ^^ (u ^^ v))) = ((a ^^ b) ^^ j) := by
  cases a <;> cases b <;> cases u <;> cases v <;> cases j <;> rfl

/-- Rectangle on a split quadratic. -/
theorem score (x y u v a b c : ℝ) :
    let f := fun s t => a*s+b*t+c*s*t
    (f x y+f x (-y))+(f u v+f u (-v))
     = (f x v+f x (-v))+(f u y+f u (-y)) := by
  dsimp
  ring

/-- Improved half-violation cost suffices for the claimed entropy loss. -/
theorem conditional (h e D l : ℝ) (he : 0 ≤ e) (hd : 0 ≤ D)
    (h₁ : h ≤ D+l/8) (h₂ : 7*l/8 ≤ 2*e+2*D) :
    h ≤ e/3+4*D/3 := by linarith

/-- Simultaneous product check for weighted illegal likelihoods. -/
theorem certificate (p q : ℝ) (hp : 0 ≤ p)
    (h : q^4 ≤ 2*p^4) (c : ℝ) (hc : 0 < c) (hc4 : c^4=2) :
    q ≤ c*p := by
  have H : q^4 ≤ (c*p)^4 := by rw [mul_pow, hc4]; exact h
  by_contra! E
  have B : c*p < q := E
  have K : 0 ≤ c*p := mul_nonneg hc.le hp
  have U : (c*p)^2 < q^2 := by nlinarith
  nlinarith only [H, mul_pos (sub_pos.mpr U) (add_pos_of_nonneg_of_pos
     (sq_nonneg (c*p)) (lt_of_le_of_lt (sq_nonneg (c*p)) U))]

#print axioms recouple
#print axioms mask
#print axioms score
#print axioms conditional
#print axioms certificate
end WeightedMaskCheck
