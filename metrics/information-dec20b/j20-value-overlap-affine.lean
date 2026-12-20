import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Algebra.Order.BigOperators.Ring.Finset

namespace RecordProjections

/-- Removing a maximal excess gives the residual dimension constraint.
a,b are dimensions on S and its union with T. -/
theorem trim (a b s t L : ℕ) (h : (b : ℤ) - L*(s+t) ≤ (a : ℤ) - L*s) :
    (b : ℤ) - a ≤ L*t := by
  linarith

/-- If there is integral slack, even a one-dimensional kernel
cannot spoil the condition on a nonempty proper subset. -/
theorem shrink (k k' t L : ℕ) (h : k < L*t) (h' : k' ≤ k+1) :
    k' ≤ L*t := h'.trans h

/-- Support weight decreases under separate maps, and injectivity lets
us enlarge the resulting sum to the entire smaller product space. -/
theorem enumerator {α β : Type*} (S : Finset α) (T : Finset β)
    (f : α → β) (hf : Set.InjOn f S) (ht : ∀ x ∈ S, f x ∈ T)
    (a : α → ℝ) (b : β → ℝ) (hb : ∀ y ∈ T, 0 ≤ b y)
    (hw : ∀ x ∈ S, a x ≤ b (f x)) :
    (∑ x ∈ S, a x) ≤ ∑ y ∈ T, b y := by
  classical
  calc
    _ ≤ ∑ x ∈ S, b (f x) := Finset.sum_le_sum hw
    _ = ∑ y ∈ S.image f, b y := (Finset.sum_image hf).symm
    _ ≤ _ := Finset.sum_le_sum_of_subset_of_nonneg
      (Finset.image_subset_iff.mpr ht) (fun y hy _ => hb y hy)

/-- Coset phases may cancel. Positivity controls either sign. -/
theorem signedBound {ι : Type*} (S : Finset ι) (a b : ι → ℝ)
    (h : ∀ i ∈ S, -b i ≤ a i ∧ a i ≤ b i) :
    -(∑ i ∈ S, b i) ≤ ∑ i ∈ S, a i ∧ (∑ i ∈ S, a i) ≤ ∑ i ∈ S, b i := by
  rw [← Finset.sum_neg_distrib]
  exact ⟨Finset.sum_le_sum (fun i hi => (h i hi).1),
    Finset.sum_le_sum (fun i hi => (h i hi).2)⟩

#print axioms trim
#print axioms shrink
#print axioms enumerator
#print axioms signedBound
end RecordProjections
