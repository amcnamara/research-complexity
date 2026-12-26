import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace SourceTags

open Finset

/-- In a no graph, candidate parts partition the non-universal
remainder. Upper degree deficits with the right sum fix every size. -/
theorem forceSizes {ι : Type*} (s : Finset ι) (missing target : ι → ℕ)
    (cap : ∀ i ∈ s, missing i ≤ target i)
    (cover : ∑ i ∈ s, target i ≤ ∑ i ∈ s, missing i) :
    ∀ i ∈ s, missing i = target i := by
  intro i hi
  by_contra h
  have lt := lt_of_le_of_ne (cap i hi) h
  exact (not_lt_of_ge cover) (sum_lt_sum cap ⟨i, hi, lt⟩)

/-- If t+1 vertices above the universal count are needed, a witness
at every recursion step cannot use just universal extensions. -/
theorem nonUniversal (k u t s good : ℕ) (h : k = u + t + 1)
    (hs : s ≤ t) (many : k-s ≤ good) : u < good := by omega

/-- A uniform actual core and a uniform random subset order both supply
the same marginal probability. -/
theorem underHalf (M : ℕ) : 2*(M/2) ≤ M ∧ M < 2*(M/2)+2 := by omega

/-- For a mass z on marked no graphs, mixing the original comparison
and balanced markers still pays a fraction of the original guarantee. -/
theorem mixed (h z base tag a : ℝ) (hh : 0 ≤ h) (ha : 0 ≤ a) (small : a ≤ 1)
    (base0 : 0 ≤ base) (tag0 : 0 ≤ tag)
    (old : h/4 - z ≤ base) (marks : z*a ≤ tag) :
    h*a/16 ≤ (base + tag)/2 := by
  rcases le_total z (h/8) with hz|hz
  · nlinarith only [hz, old, tag0, mul_le_mul_of_nonneg_left small hh]
  · nlinarith only [marks, base0, mul_le_mul_of_nonneg_right hz ha]

#print axioms forceSizes
#print axioms nonUniversal
#print axioms underHalf
#print axioms mixed

end SourceTags
