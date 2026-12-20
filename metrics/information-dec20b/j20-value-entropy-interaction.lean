import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace PrivateEntropyInteraction

/-- A bounded signed change gives two conditional kernels, event by event. -/
theorem positive (p a k : ℝ) (hk : 0 < k) (h : |a| ≤ k*p) :
    0 ≤ p+a/k ∧ 0 ≤ p-a/k := by
  rcases abs_le.mp h with ⟨hl, hr⟩
  constructor
  · have h' : -p ≤ a/k := (le_div_iff₀ hk).mpr (by nlinarith)
    linarith
  · have h' : a/k ≤ p := (div_le_iff₀ hk).mpr (by nlinarith)
    linarith

theorem garble (p a k t : ℝ) (hk : 0 < k) :
    ((1+k*t)/2)*(p+a/k) + ((1-k*t)/2)*(p-a/k) = p+t*a := by
  field_simp
  ring

/-- Actual and ideal linear terms agree in conditional expectation. -/
theorem query (d c : ℝ) (hd : 0 < d) :
    ((1+c/d)/2)*d + ((1-c/d)/2)*(-d) = c := by
  field_simp
  ring

theorem queryVariance (d c : ℝ) (hd : 0 < d) :
    ((1+c/d)/2)*(d-c)^2 + ((1-c/d)/2)*(-d-c)^2 ≤ d^2 := by
  have eq : ((1+c/d)/2)*(d-c)^2 + ((1-c/d)/2)*(-d-c)^2 = d^2-c^2 := by
    field_simp
    ring
  rw [eq]
  exact sub_le_self _ (sq_nonneg _)

#print axioms positive
#print axioms garble
#print axioms query
#print axioms queryVariance
end PrivateEntropyInteraction
