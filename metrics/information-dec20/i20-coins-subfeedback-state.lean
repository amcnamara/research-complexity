import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace StateFeedback

/-- Pointwise factorization for the Hölder estimate of each increment. -/
theorem holder (p a : ℝ) : (p*a)^3 = (p^2*a)*(p*a^2) := by ring

/-- A nonconstant set hitting the restriction loses at least one power;
'w' records the weight after dropping that power. -/
theorem potential {r w v : ℝ} (hr : 0 < r) (hw : 0 ≤ w)
    (drop : v ≤ r*w) :
    (1-r)*v ≤ r*(w-v) ∧ 0 ≤ r*w := by
  exact ⟨by linarith, mul_nonneg hr.le hw⟩

/-- On one coordinate the expected squared norm factor. -/
theorem finalPilot (δ σ v : ℝ) :
    (1-δ)*v + δ*(σ^2*v) = (1-δ*(1-σ^2))*v := by ring

#print axioms holder
#print axioms potential
#print axioms finalPilot
end StateFeedback
