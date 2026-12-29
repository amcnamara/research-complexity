import Mathlib.LinearAlgebra.Dimension.Finite
import Mathlib.LinearAlgebra.Dimension.DivisionRing
import Mathlib.Data.Finset.Max

/- Fixed successor. Statements start after taking first failure times.
   The rank lemma applies to any linear feature representation. -/
namespace FixedSuccessor
open Finset

variable {I F V W : Type} [LinearOrder I] [Fintype I]
    [Field F] [AddCommGroup V] [Module F V] [AddCommGroup W] [Module F W]

/-- An alternative agrees with the reference on all earlier features,
    but disagrees on the current one. -/
theorem independent (x : I → V) (ref : V →ₗ[F] W)
    (h : ∀ i, ∃ alt : V →ₗ[F] W, (∀ j, j < i → alt (x j) = ref (x j)) ∧
      alt (x i) ≠ ref (x i)) : LinearIndependent F x := by
  classical
  rw [Fintype.linearIndependent_iff]
  intro g heq k
  by_contra hk
  let s := univ.filter (fun i => g i ≠ 0)
  have hs : s.Nonempty := ⟨k, by simp [s, hk]⟩
  obtain ⟨i, hi, hmax⟩ := s.exists_max_image id hs
  have hgi : g i ≠ 0 := (mem_filter.mp hi).2
  obtain ⟨alt, he, hn⟩ := h i
  let L := alt - ref
  have hnz : L (x i) ≠ 0 := sub_ne_zero.mpr hn
  have hz : ∑ j, g j • L (x j) = 0 := by
    simpa only [map_sum, map_smul, map_zero] using congrArg L heq
  rw [sum_eq_single i] at hz
  · exact hnz ((smul_eq_zero.mp hz).resolve_left hgi)
  · intro j _ hji
    by_cases hj : g j = 0
    · rw [hj, zero_smul]
    have hlt : j < i := lt_of_le_of_ne (hmax j (by simp [s, hj])) hji
    have hzero : L (x j) = 0 := sub_eq_zero.mpr (he j hlt)
    rw [hzero, smul_zero]
  · simp

theorem rank_bound [Module.Finite F V] (x : I → V) (ref : V →ₗ[F] W)
    (h : ∀ i, ∃ alt : V →ₗ[F] W, (∀ j, j < i → alt (x j) = ref (x j)) ∧
      alt (x i) ≠ ref (x i)) :
    Fintype.card I ≤ Module.finrank F V :=
  (independent x ref h).fintype_card_le_finrank

/-- Every nonempty rectangular family admits a constant row or column.
    The two predicates test the two groups of predecessor records. -/
theorem slice {X Y : Type} [Nonempty X] [Nonempty Y] [Fintype X] [Fintype Y]
    (a : ℕ → X → Prop) (b : ℕ → Y → Prop) (t : X → Y → ℕ) (c : ℕ → Bool)
    (first : ∀ x y i, i < t x y → a i x ∧ b i y)
    (fail : ∀ x y, ¬ (a (t x y) x ∧ b (t x y) y)) :
    (∃ x, ∃ v, ∀ y, c (t x y) = v) ∨ (∃ y, ∃ v, ∀ x, c (t x y) = v) := by
  obtain ⟨⟨x, y⟩, _, hmin⟩ := univ.exists_min_image
    (fun p : X × Y => t p.1 p.2) univ_nonempty
  by_cases ha : a (t x y) x
  · right
    refine ⟨y, c (t x y), fun u => congrArg c ?_⟩
    apply le_antisymm _ (hmin (u, y) (mem_univ _))
    exact le_of_not_gt (fun h => fail x y ⟨ha, (first u y _ h).2⟩)
  · left
    refine ⟨x, c (t x y), fun v => congrArg c ?_⟩
    apply le_antisymm _ (hmin (x, v) (mem_univ _))
    exact le_of_not_gt (fun h => ha (first x v _ h).1)

#print axioms independent
#print axioms rank_bound
#print axioms slice
end FixedSuccessor
