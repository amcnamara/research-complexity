import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.Ring.Nat
import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Image

/-! Finite steps for projected choices and common span facts.
The physical placements, the linear algebra and the asymptotic
distributional bounds are separate arguments. -/
namespace TrueExtensions
open Finset
open scoped Classical

/-- A trial can be ignored only when an ambiguity is visible.
Each valid candidate is recovered on every unignored trial. -/
theorem test {C J : Type*} (valid : C → Prop) (skip : J → Prop)
    (out : J → C) (guard : Prop) (needed : ∀ c, valid c → guard)
    (cover : guard → ∃ j, ¬skip j)
    (extend : ∀ c, valid c → ∀ j, ¬skip j → out j = c) :
    (guard ∧ ∀ j, skip j ∨ valid (out j)) ↔ ∃ c, valid c := by
  constructor
  · rintro ⟨h, trials⟩
    obtain ⟨j, hj⟩ := cover h
    exact ⟨_, (trials j).resolve_left hj⟩
  · rintro ⟨c, hc⟩
    refine ⟨needed c hc, ?_⟩
    intro j
    by_cases hj : skip j
    · exact Or.inl hj
    · exact Or.inr (by rw [extend c hc j hj]; exact hc)

/-- Translation by a fixed witness. Also works when both
members of a translated pair are in the desired size range. -/
theorem half {V : Type*} (family marked : Finset V) (shift : V → V)
    (twice : Function.Involutive shift)
    (hit : ∀ v ∈ family, v ∈ marked ∨ shift v ∈ marked) :
    family.card ≤ 2 * marked.card := by
  have cover : family ⊆ marked ∪ marked.image shift := by
    intro v hv
    rw [mem_union]
    exact (hit v hv).imp_right fun h ↦ mem_image.mpr ⟨shift v, h, twice v⟩
  have bound := (card_le_card cover).trans (card_union_le _ _)
  have size : (marked.image shift).card ≤ marked.card := card_image_le
  omega

/-- Bad outcomes have many witnessing vectors. Every fixed vector
is a witness infrequently. Count incidences in both orders. -/
theorem incidence {X V : Type*} [Fintype X] [Fintype V] [Nonempty V]
    (bad : Finset X) (marked : X → Finset V) (loss bound : ℕ)
    (many : ∀ x ∈ bad, Fintype.card V ≤ loss * (marked x).card)
    (rare : ∀ v, (univ.filter (fun x ↦ v ∈ marked x)).card ≤ bound) :
    bad.card ≤ loss * bound := by
  have total : (∑ x, (marked x).card) ≤ Fintype.card V * bound := by
    calc
      _ = ∑ x, ∑ v, (if v ∈ marked x then 1 else 0 : ℕ) := by
          simp [← sum_filter]
      _ = ∑ v, ∑ x, (if v ∈ marked x then 1 else 0 : ℕ) := sum_comm
      _ ≤ ∑ _ : V, bound := by
          apply sum_le_sum
          intro v _
          rw [← sum_filter]
          simpa using rare v
      _ = _ := by simp
  have all : bad.card * Fintype.card V ≤ loss * bound * Fintype.card V := by
    calc
      _ = ∑ _ ∈ bad, Fintype.card V := by simp
      _ ≤ ∑ x ∈ bad, loss * (marked x).card := sum_le_sum many
      _ ≤ ∑ x, loss * (marked x).card :=
        sum_le_sum_of_subset_of_nonneg (subset_univ _) (fun _ _ _ ↦ Nat.zero_le _)
      _ = loss * ∑ x, (marked x).card := (mul_sum ..).symm
      _ ≤ loss * (Fintype.card V * bound) := Nat.mul_le_mul_left _ total
      _ = _ := by rw [Nat.mul_comm (Fintype.card V), Nat.mul_assoc]
  exact Nat.le_of_mul_le_mul_right all Fintype.card_pos

/-- Topological order, with a count of changed probes for each gate.
The auxiliary gates and signed gates may also be included. -/
theorem crossing (n root : ℕ) (changes : ℕ → ℕ) (positive : 0 < n)
    (diff : changes root = n)
    (step : ∀ i ≤ root, 3 * changes i < n ∨
      ∃ j < i, ∃ k < i, changes i ≤ changes j + changes k) :
    ∃ i ≤ root, n ≤ 3 * changes i ∧ 3 * changes i < 2 * n := by
  by_contra! hn
  have small : ∀ i ≤ root, 3 * changes i < n := by
    intro i
    induction i using Nat.strong_induction_on with
    | h i ih =>
      intro hi
      rcases step i hi with h | ⟨j, hj, k, hk, bound⟩
      · exact h
      · have := hn i hi
        have left := ih j hj (by omega)
        have right := ih k hk (by omega)
        omega
  have := small root le_rfl
  omega

/-- Whichever constant the replacement chooses, all descriptions
with small disagreement with it miss a balanced gate. -/
theorem misses {F : Type*} [Fintype F] (wrong rare errors : Finset F)
    (lo : Fintype.card F ≤ 3 * wrong.card)
    (few : 12 * rare.card < Fintype.card F)
    (triangle : wrong ⊆ rare ∪ errors) :
    Fintype.card F < 4 * errors.card := by
  have := (card_le_card triangle).trans (card_union_le _ _)
  omega

#print axioms test
#print axioms half
#print axioms incidence
#print axioms crossing
#print axioms misses
end TrueExtensions
