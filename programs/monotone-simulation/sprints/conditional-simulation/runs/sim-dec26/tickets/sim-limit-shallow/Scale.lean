import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ShallowScale

/-- Converting the second-moment thinning estimate to the unit of
    the linear score. a is v/V, b is V/U. -/
theorem relative (a b : ℝ) :
    (a*b)^3 = a^2 * (a*b^3) := by ring

/-- The amount of slope that can be paid by a separating score
    with the corrected load. -/
theorem score (level g : ℕ) (hg : g ≤ 1) :
    g + (1 + level - g) = 1 + level := by omega

/-- Each marked variable is semantically relevant after removing
    the false terms. The remaining disjoint terms are all nonempty. -/
theorem marked {ι E : Type} (J : Set ι) (block : ι → Set E)
    (nonempty : ∀ j ∈ J, (block j).Nonempty)
    (i : ι) (hi : i ∈ J) (z : E) (hz : z ∈ block i)
    (apart : ∀ j ∈ J, j ≠ i → ∀ e ∈ block j, e ∉ block i) :
    (∃ j ∈ J, block j ⊆ block i) ∧
    ¬ ∃ j ∈ J, block j ⊆ block i \ {z} := by
  refine ⟨⟨i,hi,Set.Subset.rfl⟩, ?_⟩
  rintro ⟨j,hj,sub⟩
  by_cases heq : j = i
  · subst j
    exact (sub hz).2 rfl
  · obtain ⟨e,he⟩ := nonempty j hj
    exact apart j hj heq e he (sub he).1

/-- Charging all the marked slots and subtracting the duplicate loss. -/
theorem survive (base disqualified repeats actual : ℝ)
    (gap : 3 * disqualified ≤ base)
    (collisions : 6 * repeats ≤ base)
    (lower : base - disqualified - repeats ≤ actual) :
    base ≤ 2 * actual := by
  linarith

#print axioms relative
#print axioms score
#print axioms marked
#print axioms survive

end ShallowScale
