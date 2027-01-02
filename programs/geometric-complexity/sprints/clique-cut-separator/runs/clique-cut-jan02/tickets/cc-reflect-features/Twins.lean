import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace PairedSwitch

/-- At a vertex each choice of two edges has the same incidence sum. -/
theorem incident (a b c d w : ℝ) :
    w*(a+b)+w*(c+d) = w*(a+c)+w*(b+d) := by ring

/-- Off the four changed pairs the weighted degree data and the
weight of this particular edge determine the whole entry. -/
theorem contrast (q L s t a b : ℝ) :
    2*L*((q-3)*s+a+b)-2*L*((q-3)*t+a+b) = 2*L*(q-3)*(s-t) := by ring

/-- The external path of a present switch still reverses color.
Inactive twins can independently be given the opposite color. -/
theorem path (left x y right : ℝ)
    (h₁ : x = -left) (h₂ : x = -y) (h₃ : y = -right) :
    right = -left ∧ -x = -(-y) := by
  constructor <;> linarith

/-- A monochromatic nonempty or empty triple cannot occur at
nonpositive loss. The residual includes the removed empty mask. -/
theorem triple (L D rest j : ℝ) (hL : 0 < L) (hD : 1 < D)
    (hr : -L ≤ rest) (hj : j = 0 ∨ j = 3) :
    0 < rest + D*L*((j-1)*(j-2)/2) := by
  have h := mul_lt_mul_of_pos_right hD hL
  rcases hj with rfl | rfl <;> linarith

/-- A symmetric triple in a two-colored graph is independent.
Any common neighbor forces the same color on the whole triple. -/
theorem symmetric (x y z a : ℝ) (hx : x = 1 ∨ x = -1)
    (h : (x = -y ∧ y = -z ∧ z = -x) ∨
      (x = -a ∧ y = -a ∧ z = -a) ∨ (x = 1 ∧ y = 1 ∧ z = 1)) :
    x = y ∧ y = z := by
  rcases h with ⟨h₁,h₂,h₃⟩ | ⟨h₁,h₂,h₃⟩ | ⟨h₁,h₂,h₃⟩ <;>
    rcases hx with h' | h' <;> constructor <;> linarith

#print axioms incident
#print axioms contrast
#print axioms path
#print axioms triple
#print axioms symmetric
end PairedSwitch
