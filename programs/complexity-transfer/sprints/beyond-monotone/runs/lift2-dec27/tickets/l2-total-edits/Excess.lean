import Mathlib.Data.Finset.Max
import Mathlib.Data.Finset.Powerset
import Mathlib.Data.ZMod.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic

/-!
The local edge excess argument from upper.md. Edges have two endpoints.
No regularity, simplicity, or orientation convention is needed here.
All ratios in the hypotheses and conclusion are cleared of denominators.
-/

namespace TotalEdits
open Finset

variable {E V : Type} [DecidableEq E] [DecidableEq V] (l r : E → V)

def inside (F : Finset E) (S : Finset V) : Finset E :=
  F.filter fun a => l a ∈ S ∧ r a ∈ S

omit [DecidableEq E] in
theorem inside_mono {A F : Finset E} (sub : A ⊆ F) (S : Finset V) :
    inside l r A S ⊆ inside l r F S := by
  intro a ha
  obtain ⟨h, h'⟩ := mem_filter.mp ha
  exact mem_filter.mpr ⟨sub h, h'⟩

/-- Mixed form. Only the edges of the smaller graph contribute in the intersection. -/
theorem mixed {A F : Finset E} (sub : A ⊆ F) (S T : Finset V) :
    (inside l r A S).card + (inside l r F T).card ≤
      (inside l r F (S ∪ T)).card + (inside l r A (S ∩ T)).card := by
  rw [← card_union_add_card_inter]
  apply Nat.add_le_add <;> apply card_le_card
  · intro a ha
    rcases mem_union.mp ha with h | h
    · obtain ⟨h₀, h₁, h₂⟩ := mem_filter.mp h
      exact mem_filter.mpr
        ⟨sub h₀, mem_union.mpr (.inl h₁), mem_union.mpr (.inl h₂)⟩
    · obtain ⟨h₀, h₁, h₂⟩ := mem_filter.mp h
      exact mem_filter.mpr
        ⟨h₀, mem_union.mpr (.inr h₁), mem_union.mpr (.inr h₂)⟩
  · intro a ha
    obtain ⟨hs, ht⟩ := mem_inter.mp ha
    obtain ⟨h₀, hl, hr⟩ := mem_filter.mp hs
    obtain ⟨_, hl', hr'⟩ := mem_filter.mp ht
    exact mem_filter.mpr ⟨h₀, mem_inter.mpr ⟨hl, hl'⟩, mem_inter.mpr ⟨hr, hr'⟩⟩

/-- Once edges inside the maximizing set have been removed to leave a pseudoforest,
the residual graph satisfies (2) on every set in the budget. -/
theorem residual {A F : Finset E} (sub : A ⊆ F) {b D : ℕ} (pos : 0 < D)
    (cap : ∀ S : Finset V, S.card ≤ b → (inside l r F S).card ≤ S.card + D)
    (T : Finset V) (ht : T.card ≤ b)
    (best : ∀ R : Finset V, R.card ≤ b →
      b * (inside l r F R).card + (b + 2 * D) * T.card ≤
      b * (inside l r F T).card + (b + 2 * D) * R.card)
    (clean : ∀ R ⊆ T, (inside l r A R).card ≤ R.card)
    (S : Finset V) (hs : S.card ≤ b) :
    b * (inside l r A S).card ≤ (b + 2 * D) * S.card := by
  have half : T.card + T.card ≤ b := by
    have h := best ∅ (by simp)
    rw [card_empty, Nat.mul_zero, Nat.add_zero, Nat.add_mul, Nat.mul_assoc] at h
    have h' := Nat.mul_le_mul_left b (cap T ht)
    rw [Nat.mul_add, Nat.mul_comm b D] at h'
    apply Nat.le_of_mul_le_mul_left _ pos
    rw [Nat.mul_add]
    omega
  by_cases large : b ≤ S.card + S.card
  · have h := Nat.mul_le_mul_left b
      ((card_le_card (inside_mono l r sub S)).trans (cap S hs))
    have h' := Nat.mul_le_mul_left D large
    rw [Nat.mul_add, Nat.mul_comm b D] at h
    rw [Nat.mul_add] at h'
    rw [Nat.add_mul, Nat.mul_assoc]
    omega
  have counts := card_union_add_card_inter S T
  have bound := best (S ∪ T) (by omega)
  have edges := Nat.mul_le_mul_left b (mixed l r sub S T)
  rw [Nat.mul_add, Nat.mul_add] at edges
  have sizes := congrArg (fun z => (b + 2 * D) * z) counts
  simp only [Nat.mul_add] at sizes
  have inter := Nat.mul_le_mul_left b (clean (S ∩ T) inter_subset_right)
  have bigger := Nat.mul_le_mul_right (S ∩ T).card (Nat.le_add_right b (2 * D))
  omega

/-- For excess j+1 on a finite support U, find at least b(j+1)/k distinct
edges that each reduce the maximum by exactly one. In the application k = 2D. -/
theorem many_erasures (F : Finset E) (U : Finset V) {b k j : ℕ}
    (density : ∀ S ⊆ U, b * (inside l r F S).card ≤ (b + k) * S.card)
    (cap : ∀ S ⊆ U, (inside l r F S).card ≤ S.card + (j + 1))
    (hit : ∃ S ⊆ U, (inside l r F S).card = S.card + (j + 1)) :
    ∃ B ⊆ F, b * (j + 1) ≤ k * B.card ∧
      ∀ a ∈ B, (∀ S ⊆ U, (inside l r (F.erase a) S).card ≤ S.card + j) ∧
        ∃ S ⊆ U, (inside l r (F.erase a) S).card = S.card + j := by
  let M := U.powerset.filter fun S => (inside l r F S).card = S.card + (j + 1)
  have nonempty : M.Nonempty := by
    obtain ⟨S, hs, h⟩ := hit
    exact ⟨S, mem_filter.mpr ⟨mem_powerset.mpr hs, h⟩⟩
  obtain ⟨X, hx, least⟩ := exists_min_image M card nonempty
  obtain ⟨hx₀, hx₁⟩ := mem_filter.mp hx
  have hxU := mem_powerset.mp hx₀
  have common : ∀ Y ⊆ U, (inside l r F Y).card = Y.card + (j + 1) → X ⊆ Y := by
    intro Y hyU hy
    have hu := cap (X ∪ Y) (union_subset hxU hyU)
    have hiU := Subset.trans (inter_subset_left (s₁ := X) (s₂ := Y)) hxU
    have hi := cap _ hiU
    have hsum := mixed l r (Subset.refl F) X Y
    have hsize := card_union_add_card_inter X Y
    have hxy := least (X ∩ Y) (mem_filter.mpr ⟨mem_powerset.mpr hiU, by omega⟩)
    have heq := eq_of_subset_of_card_le inter_subset_left hxy
    exact heq ▸ (show X ∩ Y ⊆ Y from inter_subset_right)
  refine ⟨inside l r F X, filter_subset _ _, ?_, ?_⟩
  · have h := density X hxU
    rw [hx₁, Nat.mul_add, Nat.add_mul] at h
    have h' := Nat.mul_le_mul_left k (show X.card ≤ (inside l r F X).card by omega)
    omega
  intro a ha
  have erase (S : Finset V) : inside l r (F.erase a) S = (inside l r F S).erase a := by
    ext e
    simp only [inside, mem_filter, mem_erase, and_assoc]
  constructor
  · intro Y hy
    have h := cap Y hy
    rw [erase]
    by_cases top : (inside l r F Y).card = Y.card + (j + 1)
    · obtain ⟨ha₀, hl, hr⟩ := mem_filter.mp ha
      have inc := common Y hy top
      have haY : a ∈ inside l r F Y := mem_filter.mpr ⟨ha₀, inc hl, inc hr⟩
      have h' := card_erase_add_one haY
      omega
    · have h' := card_le_card (erase_subset a (inside l r F Y))
      omega
  · refine ⟨X, hxU, ?_⟩
    rw [erase]
    have h := card_erase_add_one ha
    omega

/-- A color with only one free edge cannot retain both values under a single parity. -/
theorem isolate (S : Finset E) {a : E} (ha : a ∈ S) (x y : E → ZMod 2)
    (fixed : ∀ e ∈ S.erase a, x e = y e) (parity : ∑ e ∈ S, x e = ∑ e ∈ S, y e) :
    x a = y a := by
  rw [← add_sum_erase _ _ ha, ← add_sum_erase S y ha, sum_congr rfl fixed] at parity
  exact add_right_cancel parity

#print axioms TotalEdits.residual
#print axioms TotalEdits.many_erasures
#print axioms TotalEdits.isolate

end TotalEdits
