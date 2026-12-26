import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.Linarith

namespace EdgeClasses

/-- An unordered pair of transitions determines how the two orderings
match at both ends of the link, whenever each end is a disagreement. -/
theorem straight {S : Type} [DecidableEq S] {a b c d x y : S}
    (ha : a ≠ b) (hc : c ≠ d)
    (he : (x,y) = (a,c) ∨ (x,y) = (b,d)) : (x = a ↔ y = c) := by
  rcases he with h|h <;> simp at h
  · rw [h.1, h.2]
    simp
  · simp [h.1, h.2, Ne.symm ha, Ne.symm hc]

/-- Group the flag evaluations by the union of their two path supports.
When all strict subsets are already known, there is just one new coefficient. -/
theorem recover {E : Type} [DecidableEq E] (s : Finset E) (f : Finset E → ℝ)
    (proper : ∀ t, t ⊂ s → f t = 0)
    (all : ∑ t ∈ s.powerset, f t = 0) : f s = 0 := by
  rw [Finset.sum_eq_single s] at all
  · exact all
  · intro t h ne
    exact proper t ⟨Finset.mem_powerset.mp h, fun back =>
      ne (Finset.Subset.antisymm (Finset.mem_powerset.mp h) back)⟩
  · simp

#print axioms straight
#print axioms recover
end EdgeClasses
