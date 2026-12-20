import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/-! l = log₂ 3. The gain above the singleton output bound is h.
The extra allowance z is zero before 1/2 and 1/3 - a(t) thereafter.
The cases use input support sizes 3, 2 and 1 in that order. -/
namespace PrivateReveal

theorem gain {l t z x h : ℝ} (lo : 1 ≤ l) (hi : l ≤ 2)
    (ht : t ≤ 1) (hz : 0 ≤ z)
    (cases : (x ≤ l ∧ h ≤ 0) ∨
             (x ≤ 1 ∧ h ≤ 1-t+z) ∨
             (x ≤ 0 ∧ h ≤ (1-t)*l+z)) :
    (l - 1) * h ≤ (1-t+z) * (l-x) := by
  have hl := sub_nonneg.mpr lo
  have hw : 0 ≤ 1-t+z := by linarith
  rcases cases with ⟨hx,hh⟩ | ⟨hx,hh⟩ | ⟨hx,hh⟩
  · exact (mul_nonpos_of_nonneg_of_nonpos hl hh).trans
      (mul_nonneg hw (sub_nonneg.mpr hx))
  · nlinarith [mul_le_mul_of_nonneg_left hh hl, mul_le_mul_of_nonneg_left hx hw]
  · nlinarith [mul_le_mul_of_nonneg_left hh hl, mul_le_mul_of_nonneg_left hx hw,
      mul_nonneg (sub_nonneg.mpr ht) (mul_nonneg (show 0 ≤ l by linarith) (sub_nonneg.mpr hi))]

theorem encoderCharge {r base slope j loss : ℝ} (hj : 0 ≤ j) (hs : slope ≤ 1)
    (h : base - slope * j ≤ r - j + loss) : base ≤ r + loss := by
  nlinarith [mul_le_mul_of_nonneg_right hs hj]

#print axioms gain
#print axioms encoderCharge
end PrivateReveal
