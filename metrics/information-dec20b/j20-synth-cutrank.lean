import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace CutRank
open Finset

/-- If any s pivot tests pass simultaneously with probability at most
2^(-s), then the row average of the attenuated product contracts.
Weights may already include earlier pivot indicators. -/
theorem contraction {ι X : Type*} [DecidableEq ι] (s : Finset ι)
    (Ω : Finset X) (z : ι → X → ℝ) (c : ℝ)
    (hc : 0 ≤ c) (hu : c ≤ 1)
    (w : X → ℝ) (b : ℝ)
    (h : ∀ t ⊆ s, (∑ x ∈ Ω, w x * ∏ i ∈ t, z i x) ≤ b * (1/2 : ℝ)^t.card) :
    (∑ x ∈ Ω, w x * ∏ i ∈ s, (c+(1-c)*z i x)) ≤ b*((1+c)/2)^s.card := by
  induction s using Finset.induction_on generalizing w b with
  | empty => simpa using h ∅ (Subset.refl ∅)
  | @insert i s hi ih =>
    have h₀ := ih w b (fun t ht => h t (ht.trans (subset_insert i s)))
    have h₁ := ih (fun x => w x*z i x) (b/2) (by
      intro t ht
      have h' := h (insert i t) (insert_subset_insert i ht)
      have hit : i ∉ t := fun he => hi (ht he)
      simp only [prod_insert hit, card_insert_of_not_mem hit, pow_succ, ← mul_assoc] at h'
      exact h'.trans (le_of_eq (by ring)))
    simp only [prod_insert hi, card_insert_of_not_mem hi, pow_succ]
    calc
      _ = c*(∑ x ∈ Ω, w x * ∏ j ∈ s, (c+(1-c)*z j x)) +
          (1-c)*(∑ x ∈ Ω, (w x*z i x) * ∏ j ∈ s, (c+(1-c)*z j x)) := by
            rw [mul_sum, mul_sum, ← sum_add_distrib]
            exact sum_congr rfl fun x _ => by ring
      _ ≤ _ := (add_le_add (mul_le_mul_of_nonneg_left h₀ hc)
        (mul_le_mul_of_nonneg_left h₁ (sub_nonneg.mpr hu))).trans (le_of_eq (by ring))

theorem mask (r m : ℝ) (k : ℝ)
    (h : m/3 ≤ k) (g : k/3 ≤ r) : m/9 ≤ r := by linarith

theorem absorb (α bad loss residual tail : ℝ)
    (h : α^2 ≤ bad + loss + residual + tail)
    (hc : residual ≤ α^2/4) (ht : tail ≤ α^2/4) :
    α^2/2 ≤ bad + loss := by linarith

#print axioms contraction
#print axioms mask
#print axioms absorb
end CutRank
