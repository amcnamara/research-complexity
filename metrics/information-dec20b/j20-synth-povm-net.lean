import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

namespace PovmNet

-- e and x denote expectations of E and A on the same unit vector.
theorem valid (q e x : ℝ) (hq : 0 < q) (he : 0 ≤ e) (he' : e ≤ 1)
    (lo : -3 ≤ x-q*e) (hi : x-q*e ≤ 3) :
    0 ≤ (x+3)/(q+6) ∧ (x+3)/(q+6) ≤ 1 ∧
    -(6/(q+6)) ≤ (x+3)/(q+6) - e ∧ (x+3)/(q+6) - e ≤ 6/(q+6) := by
  have h : 0 < q+6 := by positivity
  refine ⟨div_nonneg (by nlinarith) h.le, (div_le_iff₀ h).mpr (by nlinarith), ?_, ?_⟩
  · field_simp
    apply div_le_div_of_nonneg_right _ h.le
    linarith
  · field_simp
    apply div_le_div_of_nonneg_right _ h.le
    linarith

theorem budget (q n η : ℝ) (hq : 0 < q) (hη : 0 < η)
    (hb : 6*n ≤ q*η) : n*(6/(q+6)) ≤ η := by
  rw [← mul_div_assoc, div_le_iff₀ (by positivity)]
  linarith

#print axioms valid
#print axioms budget
end PovmNet
