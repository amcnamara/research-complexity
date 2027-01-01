import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.LinearIndependent.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace PriceBanks

open Finset

/-- Replacing selected disjoint parts in a partition by one label
for their union determines its whole row, even against an old part. -/
theorem union_row {ι : Type*} (s : Finset ι) (r : ι → ℝ) (c b a : ℝ)
    (before : (∑ i ∈ s, r i) + c = a) (after : b + c = a) :
    b = ∑ i ∈ s, r i := by linarith

/-- Two opposite sides can each use copies of exactly the same
logical events. A cross entry then recovers the original one. -/
theorem copy {α : Type*} (m : α → α → ℝ) (i j l r : α)
    (symm : ∀ a b, m a b = m b a)
    (left : ∀ a, m l a = m i a)
    (right : ∀ a, m r a = m j a) :
    m l r = m i j := by
  rw [left, symm i r, right, symm j i]

/-- A choice between nothing and one event from a bank must
violate the fixed equation at least once. -/
theorem reveal (a b v : ℝ) (h : v ≠ 0) : a ≠ b ∨ a + v ≠ b := by
  by_cases eq : a = b
  · right
    rw [eq]
    exact fun h' => h (by linarith)
  · exact Or.inl eq

/-- One fair switch in the last row of the rectangular pivot test.
Scalar statements are applied after choosing a detecting column. -/
theorem last_pair (c u r : ℝ) (h : c ≠ 0) (hu : u ≠ 0) :
    r ≠ 0 ∨ c*u+r ≠ 0 := by
  by_cases hr : r = 0
  · right
    rw [hr, add_zero]
    exact mul_ne_zero h hu
  · exact Or.inl hr

/-- Pool the independent entries from different chosen bank pairs.
Each local dual functional vanishes outside its bank pair. -/
theorem pool {ι V : Type*} [Fintype ι] [AddCommGroup V] [Module ℝ V]
    (v : ι → V) (L : ι → V →ₗ[ℝ] ℝ) (own : ∀ i, L i (v i) = 1)
    (other : ∀ i j, j ≠ i → L i (v j) = 0) :
    LinearIndependent ℝ v := by
  classical
  refine Fintype.linearIndependent_iff.mpr fun a ha i => ?_
  have h := congrArg (L i) ha
  rw [map_sum, map_zero, sum_eq_single i] at h
  · simpa [map_smul, own] using h
  · intro j _ hji
    rw [map_smul, other i j hji, smul_zero]
  · simp

/-- The common certificate makes the complementary coordinates
orthogonal to the price. -/
theorem disjoint_mask {ι : Type*} [Fintype ι] (v u : ι → ℝ)
    (hv : ∀ i, v i ≠ 0 → u i = 0) :
    ∑ i, v i * u i = 0 := by
  apply sum_eq_zero
  intro i _
  by_cases h : v i = 0
  · rw [h, zero_mul]
  · rw [hv i h, mul_zero]

#print axioms union_row
#print axioms copy
#print axioms reveal
#print axioms last_pair
#print axioms pool
#print axioms disjoint_mask

end PriceBanks
