import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Average dimensions of sections. Width is a global bound on one function.
   The escape assumption holds with p = 2^d on a Boolean cube for degree d. -/
namespace SectionCharge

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

theorem charge [Nonempty X] (P : X → Submodule K V) (F : Set (X → V))
    (w p s : ℕ) (cap : ∀ x, finrank K (P x) ≤ s)
    (inside : ∀ f ∈ F, ∀ x, f x ∈ P x)
    (width : ∀ f ∈ F, finrank K (Submodule.span K (Set.range f)) ≤ w)
    (esc : ∀ f ∈ F, ∀ W : Submodule K V, (∃ x, f x ∉ W) →
      Fintype.card X ≤ p * hits f W) :
    ∃ U : Submodule K V, (∀ f ∈ F, ∀ x, f x ∈ U) ∧ finrank K U ≤ w*p*s := by
  let N := Fintype.card X
  have aux (n : ℕ) (W : Submodule K V) (fuel : finrank K V ≤ finrank K W + n)
      (paid : N * finrank K W ≤ w*p*mass P W) :
      ∃ U : Submodule K V, (∀ f ∈ F, ∀ x, f x ∈ U) ∧ finrank K U ≤ w*p*s := by
    induction n using Nat.strong_induction_on generalizing W with
    | h n ih =>
      by_cases done : ∀ f ∈ F, ∀ x, f x ∈ W
      · refine ⟨W, done, ?_⟩
        have hb : mass P W ≤ N*s := by
          calc
            _ ≤ ∑ _x : X, s := Finset.sum_le_sum fun x _ =>
              (Submodule.finrank_mono (show P x ⊓ W ≤ P x from inf_le_left)).trans (cap x)
            _ = _ := by simp [N]
        have hN : 0 < N := Fintype.card_pos
        apply Nat.le_of_mul_le_mul_left _ hN
        calc
          _ ≤ _ := paid
          _ ≤ w*p*(N*s) := Nat.mul_le_mul_left _ hb
          _ = _ := by ring
      push_neg at done
      obtain ⟨f, hf, x, hx⟩ := done
      let Y := Submodule.span K (Set.range f)
      have hy : f x ∈ Y := Submodule.subset_span (Set.mem_range_self x)
      have hlt : W < W ⊔ Y := lt_iff_le_not_le.mpr ⟨le_sup_left, fun he =>
        hx (he (Submodule.mem_sup_right hy))⟩
      have hdim := Submodule.finrank_lt_finrank_of_lt hlt
      have hmax := (W ⊔ Y).finrank_le
      have hle : finrank K (W ⊔ Y : Submodule K V) ≤ finrank K W + w := by
        have hw : finrank K Y ≤ w := width f hf
        have hd := W.finrank_sup_add_finrank_inf_eq Y
        omega
      apply ih (n-1) (by omega) (W ⊔ Y) (by omega)
      have hx' := esc f hf W ⟨x,hx⟩
      have inc := increase P f (inside f hf) W
      calc
        _ ≤ N*(finrank K W+w) := Nat.mul_le_mul_left _ hle
        _ = N*finrank K W + N*w := by ring
        _ ≤ w*p*mass P W + (p*hits f W)*w := Nat.add_le_add paid (Nat.mul_le_mul_right w hx')
        _ = w*p*(mass P W + hits f W) := by ring
        _ ≤ _ := Nat.mul_le_mul_left _ inc
  exact aux (finrank K V) ⊥ (by simp) (by simp)

#print axioms increase
#print axioms charge
end SectionCharge
