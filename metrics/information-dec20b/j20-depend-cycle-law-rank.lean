import Mathlib.MeasureTheory.Measure.Haar.NormedSpace

namespace CycleRank
open Finset

/-- The two pair sums are fixed across the words being compared. -/
theorem polarize (x y a b x' y' a' b' : ℝ) :
    (a-x)*(a'-x') - (b-x)*(b'-x') -
      ((a-y)*(a'-y') - (b-y)*(b'-y')) =
      -(x-y)*(a'-b') - (x'-y')*(a-b) := by ring

/-- Unordered pairs conceal a fixed fraction of the squared input variation. -/
theorem pair_loss (p q x y : ℝ) (hp : 0 < p) (hq : 0 < q) :
    p*x^2+q*y^2 - (p*x+q*y)^2/(p+q) = p*q/(p+q)*(x-y)^2 := by
  have h : p + q ≠ 0 := by positivity
  field_simp
  ring

/-- After removing the largest coordinate, the remaining point is small. -/
theorem eliminate (x y a b d : ℝ)
    (ha : a ≠ 0) (hb : |b| ≤ |a|) (h : |a*x+b*y| ≤ d) :
    |x| ≤ d/|a| + |y| := by
  have ha' : 0 < |a| := abs_pos.mpr ha
  rw [← sub_le_iff_le_add, le_div_iff₀ ha', sub_mul]
  have hv : |a*x| ≤ d + |a| * |y| := by
    rw [show a*x = a*x+b*y+-(b*y) by ring]
    apply le_trans (abs_add_le _ _)
    rw [abs_neg, abs_mul]
    exact add_le_add h (mul_le_mul_of_nonneg_right hb (abs_nonneg _))
  rw [abs_mul] at hv
  nlinarith

/-- A sublinear information bound on every residual term suffices. -/
theorem absorb (i e r c : ℝ) (h : i ≤ (1-c)*(i+e)+r) :
    c*i ≤ (1-c)*e+r := by linarith

#print axioms polarize
#print axioms pair_loss
#print axioms eliminate
#print axioms absorb
end CycleRank
