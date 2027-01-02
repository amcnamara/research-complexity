import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MaskViews
open Finset

/-- The loss of one more selected bit depends linearly on the old hit count. -/
noncomputable def g (j : ℝ) : ℝ := (j-1)*(j-2)/2

/-- A trade cancels the common core and moves an interaction. -/
theorem trade (core a b c z : ℝ) :
    g (core+b+c) + g (core+a+z) - g (core+a+c) - g (core+b+z) =
    (b-a)*(c-z) := by
  unfold g
  ring

/-- The four-edge constant trade on a general word changes loss by at most one. -/
theorem step (a b c z : ℝ) (ha : |b-a| ≤ 1) (hc : |c-z| ≤ 1) :
    |(b-a)*(c-z)| ≤ 1 := by
  rw [abs_mul]
  simpa using mul_le_mul ha hc (abs_nonneg _) zero_le_one

/-- At most 'seen' choices of a random tie can detect a piece.
    The tie is indexed by independent singletons in all groups. -/
theorem survive {ι : Type} (s bad : Finset ι) (f : ι → ℝ)
    (e m seen : ℝ) (hm : 0 ≤ m) (he : 0 ≤ e)
    (hc : m*(bad.card : ℝ) ≤ seen*(s.card : ℝ))
    (hf : ∀ i ∈ s, 0 ≤ f i) (hmiss : ∀ i ∈ s, i ∉ bad → f i = e) :
    (m-seen)*(s.card : ℝ)*e ≤ m*∑ i ∈ s, f i := by
  classical
  have hu : ((s \ bad).card : ℝ)*e ≤ ∑ i ∈ s, f i := by
    have h : ∑ _i ∈ s \ bad, e ≤ ∑ i ∈ s, f i := by
      calc
        _ = ∑ i ∈ s \ bad, f i := sum_congr rfl fun i hi =>
          (hmiss i (mem_sdiff.mp hi).1 (mem_sdiff.mp hi).2).symm
        _ ≤ _ := sum_le_sum_of_subset_of_nonneg sdiff_subset
          (fun i hi _ => hf i hi)
    simpa using h
  have hsub : s ⊆ (s \ bad) ∪ bad := by
    intro i hi
    by_cases h : i ∈ bad
    · exact mem_union_right _ h
    · exact mem_union_left _ (mem_sdiff.mpr ⟨hi, h⟩)
  have hsize := (card_le_card hsub).trans (card_union_le _ _)
  have hr : (s.card : ℝ) ≤ ((s \ bad).card : ℝ) + (bad.card : ℝ) := by
    exact_mod_cast hsize
  have hle : (m-seen)*(s.card : ℝ) ≤ m*((s \ bad).card : ℝ) := by
    linarith only [hc, mul_le_mul_of_nonneg_left hr hm]
  exact (mul_le_mul_of_nonneg_right hle he).trans
    (by rw [mul_assoc]; exact mul_le_mul_of_nonneg_left hu hm)

/-- Different pieces may have different exceptional ties. -/
theorem charge {ι : Type} (s : Finset ι) (base avg : ι → ℝ)
    (m b cost shift : ℝ) (h : ∀ i ∈ s, (m-2*b)*base i ≤ m*avg i)
    (h₀ : ∑ i ∈ s, base i = cost+shift) (h₁ : ∑ i ∈ s, avg i = shift) :
    (m-2*b)*(cost+shift) ≤ m*shift := by
  have hx := sum_le_sum h
  rwa [← mul_sum, ← mul_sum, h₀, h₁] at hx

#print axioms trade
#print axioms step
#print axioms survive
#print axioms charge
end MaskViews
