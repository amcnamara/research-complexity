import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace SectionSlopes

/-- If both heights win at the boundary price their supports
give the desired chord, even at a tie. -/
theorem supporting (s t v fs ft cap : ℝ)
    (hs : fs - s*v = cap) (ht : ft - t*v = cap) :
    ft - fs = (t-s)*v := by linarith

/-- Positive and negative segment mass at any fixed total.
The two inequalities coincide with the two sides of the tent. -/
theorem boxBound (a x y : ℝ) (hx : x ≤ a) (hy : 0 ≤ y) :
    x-y ≤ a - |x+y-a| := by
  have h : |x+y-a| ≤ a-(x-y) := abs_le.mpr ⟨by linarith, by linarith⟩
  linarith

/-- A chord well inside either outer linear region misses the test. -/
theorem outside (s t a w l fs ft : ℝ) (hst : s < t) (hl : 1 < l)
    (left : t ≤ a → l*(t-s) ≤ ft-fs)
    (right : a+w ≤ s → l*(t-s) ≤ fs-ft)
    (close : |ft-fs| ≤ t-s) : a < t ∧ s < a+w := by
  have gap := mul_lt_mul_of_pos_right hl (sub_pos.mpr hst)
  obtain ⟨lo,hi⟩ := abs_le.mp close
  constructor
  · by_contra! bad
    linarith [left bad]
  · by_contra! bad
    linarith [right bad]

/-- Error of chord slope at most one forces its midpoint into a
disjoint interval about the selected subset sum. Values divided by L. -/
theorem localize (s t a w fs ft e r D : ℝ)
    (ta : a ≤ t) (sa : s ≤ a+w)
    (atS : |fs - (a - |s-a|)| ≤ e)
    (atT : |ft - (a - |t-a|)| ≤ e)
    (close : |ft-fs| ≤ r)
    (small : 2*e + r + 2*w < D) (hw : 0 ≤ w) :
    |(s+t)-2*a| < D := by
  rw [abs_of_nonneg (sub_nonneg.mpr ta)] at atT
  obtain ⟨ls,us⟩ := abs_le.mp atS
  obtain ⟨lt,ut⟩ := abs_le.mp atT
  obtain ⟨lc,uc⟩ := abs_le.mp close
  have hab : |s-a| ≤ a-s+2*w := abs_le.mpr ⟨by linarith, by linarith⟩
  have hba := neg_le_abs (s-a)
  exact abs_lt.mpr ⟨by linarith, by linarith⟩

theorem distinct (s t a b D : ℝ) (h : a+D ≤ b)
    (left : |s+t-2*a| < D) (right : |s+t-2*b| < D) : False := by
  linarith [(abs_lt.mp left).2, (abs_lt.mp right).1]

#print axioms supporting
#print axioms boxBound
#print axioms outside
#print axioms localize
#print axioms distinct
end SectionSlopes
