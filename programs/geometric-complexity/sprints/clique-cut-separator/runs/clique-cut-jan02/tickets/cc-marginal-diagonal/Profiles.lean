import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace CutProfiles

/-- If two possible readings differ by more than width and the entire
    uncertainty from the remaining rows, they cannot have the same report. -/
theorem separate (x y r s t w : ℝ) (h : t+w < x-y) (ht : s-r ≤ t)
    (hbox : x+r-(y+s) ≤ w) : False := by
  linarith

/-- The change from the first option to the second and the reverse
    change at a potentially different score. -/
theorem overlap (p q d : ℝ) (ha : 0 ≤ p+d/2) (hb : 0 ≤ -q+d/2)
    (heq : p = q) : 0 ≤ d := by linarith

/-- Computing the scalar contrast change by expansion at the first cut. -/
theorem switch (value first second diag interaction : ℝ) :
    value + first - second + diag/2 - interaction - value =
    (first - second - interaction) + diag/2 := by ring

/-- The difference of contributions from any two binary continuations
    is bounded by the sum of absolute interactions. -/
theorem tail {ι : Type*} (s : Finset ι) (v x y : ι → ℝ)
    (hx : ∀ i ∈ s, x i = 0 ∨ x i = 1)
    (hy : ∀ i ∈ s, y i = 0 ∨ y i = 1) :
    ∑ i ∈ s, v i*x i - ∑ i ∈ s, v i*y i ≤ ∑ i ∈ s, |v i| := by
  rw [← Finset.sum_sub_distrib]
  apply Finset.sum_le_sum
  intro i hi
  rcases hx i hi with h|h <;> rcases hy i hi with g|g <;>
    rw [h,g] <;> simp [neg_le_abs, le_abs_self, abs_nonneg]

/-- The same continuation can follow the cheaper prefix. -/
theorem retain (prefix₁ prefix₂ suffix edge₁ edge₂ : ℝ)
    (hc : prefix₁ ≤ prefix₂) (he : edge₁ = edge₂) :
    prefix₁+suffix+edge₁ ≤ prefix₂+suffix+edge₂ := by linarith

#print axioms separate
#print axioms overlap
#print axioms switch
#print axioms tail
#print axioms retain

end CutProfiles
