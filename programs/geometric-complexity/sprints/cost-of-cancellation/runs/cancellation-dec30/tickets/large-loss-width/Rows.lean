import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace LargeLoss

/-- Only terms changing when the interchanged labels swap roles.
s is the sum of common selectors. u and v are weighted payload sums. -/
def partialScore (p l i j s u v : ℝ) :=
  p*i + j - 2*p*i*s - (2*l-1)*j*s - i*u + 2*j*v

theorem difference (p l i j s u v : ℝ) :
    partialScore p l i j s u v - partialScore p l j i s u v =
      (i-j)*(p-1-(2*p-2*l+1)*s-(u+2*v)) := by
  unfold partialScore
  ring

/-- On the image the score difference factors through frozen readings.
This need only hold on displacements from one chosen point. -/
theorem cooptimizer {α : Type*} (w v f : α → ℝ) (q : α)
    (transfer : ∀ x, (w x - v x) - (w q - v q) = f x - f q)
    (frozen : ∀ x, f x = f q) (maximizes : ∀ x, w x ≤ w q) :
    ∀ x, v x ≤ v q := by
  intro x
  linarith only [transfer x, frozen x, maximizes x]

/-- Which cost survives a jump along a generic price line. -/
theorem scaledJump (a b j k r s : ℝ) (scale : s ≤ r)
    (jump : 0 ≤ k - j) (parallelJump : b - a = r * (k - j)) :
    a - s * j ≤ b - s * k := by
  linarith only [parallelJump, mul_le_mul_of_nonneg_right scale jump]

#print axioms difference
#print axioms cooptimizer
#print axioms scaledJump

end LargeLoss
