import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace PairedGradient

/-- d denotes the square-root floor. The equation also allows nulls. -/
theorem point (p s d g : ℝ) (hp : 0 ≤ p) (hd : 0 ≤ d)
    (hg : 0 ≤ g) (eq : g * max s d = p^2)
    (zero : max s d = 0 → g = 0) :
    (p-s)^2 - d^2 ≤ 2*(p-s)*(g-s) := by
  rcases le_total p s with h | h
  · have l : g ≤ p := by
      rcases eq_or_lt_of_le (hd.trans (le_max_right s d)) with he | hl
      · rw [zero he.symm]
        exact hp
      · apply le_of_mul_le_mul_right _ hl
        rw [eq, pow_two]
        exact mul_le_mul_of_nonneg_left (h.trans (le_max_left s d)) hp
    nlinarith [mul_nonneg (sub_nonneg.mpr h) (sub_nonneg.mpr l), sq_nonneg (p-s), sq_nonneg d]
  · rcases le_total p d with hpd | hdp
    · nlinarith [sq_nonneg (p-s-d), mul_nonneg (sub_nonneg.mpr h) (sub_nonneg.mpr hpd),
        mul_nonneg (sub_nonneg.mpr h) hg]
    · have l : p ≤ g := by
        by_contra! hgt
        have he := mul_le_mul_of_nonneg_left (max_le h hdp) hg
        nlinarith [mul_pos (sub_pos.mpr hgt) (lt_of_le_of_lt hg hgt)]
      nlinarith [mul_nonneg (sub_nonneg.mpr h) (sub_nonneg.mpr l), sq_nonneg (p-s), sq_nonneg d]

/-- Projection identity with a signed cross term. -/
theorem discard (before after lost pairing budget : ℝ)
    (pos : 0 ≤ lost) (decomp : after = before-lost+2*pairing)
    (bound : pairing ≤ budget) : after ≤ before+2*budget := by
  linarith

theorem step (new old a grad floor cross : ℝ) (ha : 0 ≤ a)
    (exact : new = old-2*a*cross+a^2*grad)
    (dir : old-floor ≤ 2*cross) :
    new ≤ (1-a)*old+a*floor+a^2*grad := by
  nlinarith [mul_le_mul_of_nonneg_left dir ha]

#print axioms point
#print axioms discard
#print axioms step
end PairedGradient
