import Mathlib.Combinatorics.SetFamily.LYM
import Mathlib.Data.Rat.Cast.Order
import Mathlib.Tactic.Linarith

/-! Capacity of label chains, conditional on the geometric flag certificates. -/
namespace DegreeFlags
open Finset

variable {J X T : Type*} [Fintype X]

/-- For any order of labels the prefixes seen at one rank are comparable,
    even if two flags specify different prefix lengths there. -/
theorem prefix_capacity [Fintype T] (events : X → Finset T)
    (trace : X → ℕ → Finset J)
    (different : ∀ i j, i ≠ j → ∃ r,
       ¬ trace i r ⊆ trace j r ∧ ¬ trace j r ⊆ trace i r)
    (chain : ∀ i j t, t ∈ events i → t ∈ events j → ∀ r,
       trace i r ⊆ trace j r ∨ trace j r ⊆ trace i r) :
    (∑ i, (events i).card) ≤ Fintype.card T := by
  classical
  have dis : (univ : Finset X).toSet.PairwiseDisjoint events := by
    intro i _ j _ ne
    obtain ⟨r, hr, hr'⟩ := different i j ne
    apply disjoint_left.mpr
    intro t hi hj
    exact (chain i j t hi hj r).elim hr hr'
  rw [← card_biUnion dis]
  exact card_le_univ _

/-- A single codimension can only use the available layers of the subset lattice. -/
theorem rank_capacity [Fintype J] (trace : X → Finset J)
    (separate : ∀ i j, trace i ⊆ trace j → i = j)
    (c h M : ℕ)
    (lengths : ∀ i, c ≤ (trace i).card ∧ (trace i).card ≤ c * h)
    (bound : ∀ k, c ≤ k → k ≤ c * h → k ≤ Fintype.card J →
       (Fintype.card J).choose k ≤ M) :
    Fintype.card X ≤ M := by
  classical
  let A : Finset (Finset J) := univ.image trace
  have anti : IsAntichain (· ⊆ ·) A.toSet := by
    intro s hs t ht ne sub
    obtain ⟨i, _, rfl⟩ := mem_image.mp hs
    obtain ⟨j, _, rfl⟩ := mem_image.mp ht
    exact ne (congrArg trace (separate i j sub))
  have lym : ∑ s ∈ A, ((Fintype.card J).choose s.card : ℚ)⁻¹ ≤ 1 :=
    lubell_yamamoto_meshalkin_inequality_sum_inv_choose anti
  have est : (A.card : ℚ) ≤ M := calc
    (A.card : ℚ) = ∑ _s ∈ A, (1 : ℚ) := by simp
    _ ≤ ∑ s ∈ A, (M : ℚ) * ((Fintype.card J).choose s.card : ℚ)⁻¹ := by
      refine sum_le_sum ?_
      intro s hs
      obtain ⟨i, _, rfl⟩ := mem_image.mp hs
      have pos : (0 : ℚ) < (Fintype.card J).choose (trace i).card :=
        Nat.cast_pos.mpr (Nat.choose_pos (card_le_univ _))
      rw [← div_eq_mul_inv, le_div_iff₀ pos, one_mul]
      exact_mod_cast bound _ (lengths i).1 (lengths i).2 (card_le_univ _)
    _ ≤ M := by
      rw [← mul_sum]
      simpa using mul_le_mul_of_nonneg_left lym (Nat.cast_nonneg M)
  have inj : Function.Injective trace := fun i j eq => separate i j (le_of_eq eq)
  have size : A.card = Fintype.card X := by simp [A, card_image_of_injective _ inj]
  rw [size] at est
  exact_mod_cast est

#print axioms prefix_capacity
#print axioms rank_capacity
end DegreeFlags
