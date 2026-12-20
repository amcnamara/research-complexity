import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace IndependentAnchor

/-- If the projected variation satisfies (3), the term with square root
    of the remainder is absorbed by the remainder itself. -/
theorem absorb (scale t v r l e : ℝ) (ht : 0 ≤ t)
    (hs : 0 < scale) (hv : scale * l ≤ v * (scale + r))
    (he : scale * e = t * v) :
    t * l - r^2 ≤ t * v + e^2 / 4 := by
  have h : t * l ≤ t * v + e * r := by
    apply le_of_mul_le_mul_left _ hs
    nlinarith only [mul_le_mul_of_nonneg_left hv ht,
      congrArg (fun x => x * r) he]
  nlinarith only [h, sq_nonneg (r - e/2)]

/-- Reverse information cannot have a square root below the scale
    fixed by the projected variation. Constants absorbed in v. -/
theorem price (s u v : ℝ) (hs : 0 < s) (hu : 0 ≤ u) (hv : 0 ≤ v)
    (h : s^2 ≤ s * (u*v) + (u*v)^2) : s/2 ≤ u*v := by
  by_contra! h'
  nlinarith only [h, mul_nonneg hu hv, hs,
    mul_pos (sub_pos.mpr h') (show 0 < 2*s+u*v by
      linarith only [hs, mul_nonneg hu hv]), sq_pos_of_pos hs]

/-- The flag inequality in squared form propagates the scale backwards. -/
theorem previous (s a b c e p q : ℝ) (hs : 0 < s) (he : 0 ≤ e)
    (hb : 0 ≤ b) (hba : a ≤ b)
    (h : a^2 * c = s * b^2) (hq : q ≤ c)
    (test : p ≤ e*a ∨ s*p^2 ≤ (e*a)^2*q) : p ≤ e*b := by
  rcases test with ht | ht
  · exact ht.trans (mul_le_mul_of_nonneg_left hba he)
  · have h2 : p^2 ≤ (e*b)^2 := by
      apply le_of_mul_le_mul_left _ hs
      nlinarith only [ht, mul_le_mul_of_nonneg_left hq (sq_nonneg (e*a)),
        congrArg (fun x => e^2*x) h]
    nlinarith only [h2, mul_nonneg he hb]

#print axioms absorb
#print axioms price
#print axioms previous
end IndependentAnchor
