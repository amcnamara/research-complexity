import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace Dilation

/-- The mixed feasible column reaches the mixed bound at an old maximizer.
    Rows here are original inequality readings, before dividing by t. -/
theorem rightSide {I : Type} (old : I → ℝ) (i : I) (t base : ℝ)
    (best : ∀ j, old j ≤ old i) :
    ∀ j, old j + (t-1)*base ≤ old i + (t-1)*base := by
  intro j
  exact add_le_add_right (best j) _

/-- If t < 1 then the unexpanded translation already does as well.
    All support readings use one price. -/
theorem discard (t c q hc hq : ℝ) (ht : t ≤ 1)
    (hc' : c ≤ hc) (hq' : q ≤ hq) :
    t*(hq-q) ≤ hc+hq-(q+(1-t)*c)-t*hc := by
  nlinarith [mul_nonneg (sub_nonneg.mpr ht) (sub_nonneg.mpr hc'),
    mul_nonneg (sub_nonneg.mpr ht) (sub_nonneg.mpr hq')]

/-- Under a common positive rescaling, contraction gives the required cap
    from any upper bound on the old support. -/
theorem cap (t price h base hc hr scale err q : ℝ) (ht : 0 < t)
    (translation : t*q = h + (t-1)*base)
    (output : t*price ≤ hr + (t-1)*base)
    (old : hr-h-t*hc ≤ t*scale*err) :
    price-q-hc ≤ scale*err := by
  apply le_of_mul_le_mul_left _ ht
  linarith

#print axioms rightSide
#print axioms discard
#print axioms cap
end Dilation
