import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp

namespace ShiftLoss

theorem segment (η U x : ℝ) (h : 0 < η) (ha : 1/η ≤ U)
    (hx : 0 ≤ x) (hb : x ≤ 1) : 0 ≤ x/η ∧ x/η ≤ U :=
  ⟨div_nonneg hx h.le, le_trans (div_le_div_of_nonneg_right hb h.le) ha⟩

theorem sign (xf xg u : ℝ) (h : -xf = -xg + u) : -u = xf - xg := by
  linarith

theorem rescale (η h z L u f g : ℝ) (he : 0 < η) (hu : -u = f-g) :
    η * ((h-L) - (-L + z + u/η)) = η*(h-z) + f - g := by
  field_simp
  nlinarith

#print axioms segment
#print axioms sign
#print axioms rescale
end ShiftLoss
