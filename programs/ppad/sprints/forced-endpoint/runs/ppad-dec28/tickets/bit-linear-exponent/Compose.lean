import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.Chebyshev
import Mathlib.Algebra.BigOperators.Ring.Finset

namespace SpreadCompose
open Finset

variable {A X Y : Type} [DecidableEq A]

/-- A link mass, allowing many indices to represent the same pattern. -/
noncomputable def above (s : Finset X) (w : X → ℝ) (E : X → Finset A) (B : Finset A) :=
  ∑ x ∈ s, if B ⊆ E x then w x else 0

/-- Add a random residual to the first pattern. The second distribution may
depend on the full first draw. Split a prescribed set between the draws. -/
theorem compose (s : Finset X) (u : X → Finset Y)
    (w : X → ℝ) (v : X → Y → ℝ) (E : X → Finset A) (F : X → Y → Finset A)
    (hw : ∀ x ∈ s, 0 ≤ w x) (hv : ∀ x ∈ s, ∀ y ∈ u x, 0 ≤ v x y)
    (c q : ℝ) (hc : 0 ≤ c) (hq : 0 ≤ q)
    (left : ∀ B, above s w E B ≤ q^B.card)
    (right : ∀ x ∈ s, ∀ B, above (u x) (v x) (F x) B ≤ c*q^B.card)
    (B : Finset A) :
    (∑ x ∈ s, w x * above (u x) (v x) (fun y => E x ∪ F x y) B)
       ≤ (2:ℝ)^B.card * (c*q^B.card) := by
  calc
    _ ≤ ∑ x ∈ s, ∑ T ∈ B.powerset,
          (if T ⊆ E x then w x else 0) * (c*q^(B \ T).card) := by
      refine sum_le_sum fun x hx => ?_
      let T := B ∩ E x
      have hT : T ∈ B.powerset := mem_powerset.mpr inter_subset_left
      have hE : T ⊆ E x := inter_subset_right
      apply le_trans _ (single_le_sum (f := fun U =>
        (if U ⊆ E x then w x else 0) * (c*q^(B \ U).card)) _ hT)
      · simp only [if_pos hE]
        refine mul_le_mul_of_nonneg_left (le_trans ?_ (right x hx (B \ T))) (hw x hx)
        unfold above
        apply sum_le_sum
        intro y hy
        by_cases h : B ⊆ E x ∪ F x y
        · have hF : B \ T ⊆ F x y := by
            intro a ha
            obtain ⟨hb, hn⟩ := mem_sdiff.mp ha
            exact (mem_union.mp (h hb)).resolve_left fun he => hn (mem_inter.mpr ⟨hb,he⟩)
          simp [h, hF]
        · simp only [if_neg h]
          split
          · exact hv x hx y hy
          · exact le_rfl
      · intro U _
        apply mul_nonneg _ (mul_nonneg hc (pow_nonneg hq _))
        split
        · exact hw x hx
        · exact le_rfl
    _ ≤ ∑ _T ∈ B.powerset, c*q^B.card := by
      rw [sum_comm]
      refine sum_le_sum fun T ht => ?_
      rw [← sum_mul]
      apply le_trans (mul_le_mul_of_nonneg_right (left T) (mul_nonneg hc (pow_nonneg hq _)))
      rw [mul_left_comm, ← pow_add, Nat.add_comm, card_sdiff_add_card_eq_card
        (mem_powerset.mp ht)]
    _ = _ := by rw [sum_const, nsmul_eq_mul, card_powerset, Nat.cast_pow, Nat.cast_ofNat]

end SpreadCompose

#print axioms SpreadCompose.compose
