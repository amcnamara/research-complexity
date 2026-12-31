import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- The mass, hits and intersection increment adapt slq-information/Charge.lean
   at 6d6c5111c788ef75d30b127954a869a76b61ddce. Here the price depends
   only on the ratio of incremental dimension to observed escape probability. -/
namespace WeightedEscape

open Module
open scoped Classical

variable {K V X : Type} [Field K] [AddCommGroup V] [Module K V]
  [FiniteDimensional K V] [Fintype X]

noncomputable def mass (P : X → Submodule K V) (W : Submodule K V) : ℕ :=
  ∑ x, finrank K (P x ⊓ W : Submodule K V)

noncomputable def hits (f : X → V) (W : Submodule K V) : ℕ :=
  ∑ x, if f x ∈ W then 0 else 1

theorem increase (P : X → Submodule K V) (f : X → V)
    (hf : ∀ x, f x ∈ P x) (W : Submodule K V) :
    mass P W + hits f W ≤ mass P (W ⊔ Submodule.span K (Set.range f)) := by
  unfold mass hits
  rw [← Finset.sum_add_distrib]
  refine Finset.sum_le_sum fun x _ => ?_
  have hle : P x ⊓ W ≤ P x ⊓ (W ⊔ Submodule.span K (Set.range f)) :=
    inf_le_inf_left _ le_sup_left
  split_ifs with hx
  · simpa using Submodule.finrank_mono hle
  · apply Submodule.finrank_lt_finrank_of_lt
    refine lt_iff_le_not_le.mpr ⟨hle, fun he => hx ?_⟩
    have hmem : f x ∈ Submodule.span K (Set.range f) :=
      Submodule.subset_span (Set.mem_range_self x)
    exact (he (show f x ∈ P x ⊓ (W ⊔ Submodule.span K (Set.range f)) from
      ⟨hf x, Submodule.mem_sup_right hmem⟩)).2

/-- If each step costs at most a/b dimensions per unit of escape
probability, the same ratio applies to global versus mean rank. -/
theorem weighted_charge (P : X → Submodule K V) (F : Set (X → V))
    (a b : ℕ)
    (inside : ∀ f ∈ F, ∀ x, f x ∈ P x)
    (price : ∀ f ∈ F, ∀ W : Submodule K V, (∃ x, f x ∉ W) →
      b * Fintype.card X *
        (finrank K (W ⊔ Submodule.span K (Set.range f) : Submodule K V) - finrank K W)
        ≤ a * hits f W) :
    ∃ U : Submodule K V, (∀ f ∈ F, ∀ x, f x ∈ U) ∧
      b * Fintype.card X * finrank K U ≤ a * ∑ x, finrank K (P x) := by
  let N := b * Fintype.card X
  have aux (n : ℕ) (W : Submodule K V) (fuel : finrank K V ≤ finrank K W + n)
      (paid : N * finrank K W ≤ a * mass P W) :
      ∃ U : Submodule K V, (∀ f ∈ F, ∀ x, f x ∈ U) ∧
        N * finrank K U ≤ a * ∑ x, finrank K (P x) := by
    induction n using Nat.strong_induction_on generalizing W with
    | h n ih =>
      by_cases done : ∀ f ∈ F, ∀ x, f x ∈ W
      · refine ⟨W, done, paid.trans (Nat.mul_le_mul_left a ?_)⟩
        exact Finset.sum_le_sum fun x _ =>
          Submodule.finrank_mono (show P x ⊓ W ≤ P x from inf_le_left)
      push_neg at done
      obtain ⟨f, hf, x, hx⟩ := done
      let U := W ⊔ Submodule.span K (Set.range f)
      have hlt : W < U := by
        have hy : f x ∈ Submodule.span K (Set.range f) :=
          Submodule.subset_span (Set.mem_range_self x)
        exact lt_iff_le_not_le.mpr ⟨le_sup_left, fun he =>
          hx (he (Submodule.mem_sup_right hy))⟩
      have hdim := Submodule.finrank_lt_finrank_of_lt hlt
      have hmax := U.finrank_le
      apply ih (n-1) (by omega) U (by omega)
      have hstep : N * (finrank K U - finrank K W) ≤ a * hits f W :=
        price f hf W ⟨x,hx⟩
      calc
        _ = N * finrank K W + N * (finrank K U - finrank K W) := by
          rw [← Nat.mul_add, Nat.add_sub_of_le hdim.le]
        _ ≤ a * mass P W + a * hits f W := Nat.add_le_add paid hstep
        _ = a * (mass P W + hits f W) := (Nat.mul_add _ _ _).symm
        _ ≤ a * mass P U := Nat.mul_le_mul_left _ (increase P f (inside f hf) W)
  exact aux (finrank K V) ⊥ (by simp) (by simp)

#print axioms increase
#print axioms weighted_charge
end WeightedEscape
