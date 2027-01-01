import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas

/- A mark is paid at one price and nonzero at a contact of the other.
   The generic choice, selection and tree grouping are hand arguments. -/
namespace MarkedCuts
open Finset Module
noncomputable section

variable {ι α : Type*} [Fintype ι]

/-- The basis test is made for the whole subspace supported away from
    the active coordinates. It does not assert that a single direction
    with a zero average vanishes on each mask. -/
theorem active (L : Submodule ℝ (ι → ℝ)) (c : ι → ℝ)
    (P : (ι → ℝ) →ₗ[ℝ] (α → ℝ))
    (generic : ∀ J : Set ι,
      (∀ v ∈ L, (∀ i ∉ J, v i = 0) → ∑ i, c i * v i = 0) →
      ∀ v ∈ L, (∀ i ∉ J, v i = 0) → P v = 0)
    (v : ι → ℝ) (hv : v ∈ L) (van : ∀ i, c i ≠ 0 → v i = 0) :
    P v = 0 := by
  refine generic {i | c i = 0} ?_ v hv van
  intro w _ hw
  apply sum_eq_zero
  intro i _
  by_cases h : c i = 0
  · rw [h, zero_mul]
  · rw [hw i h, mul_zero]

/-- Arbitrarily many unmarked rows can accompany the marked rows. -/
theorem partBound [Fintype α] (V : Submodule ℝ (ι → ℝ)) (J : Set ι) [Fintype J]
    (P : V →ₗ[ℝ] (α → ℝ))
    (kill : ∀ v : V, (∀ i ∈ J, v.val i = 0) → P v = 0) :
    finrank ℝ (LinearMap.range P) ≤ Fintype.card J := by
  classical
  let R : V →ₗ[ℝ] (J → ℝ) :=
    { toFun := fun v i => v.val i.val
      map_add' := by intros; rfl
      map_smul' := by intros; rfl }
  have le : LinearMap.ker R ≤ LinearMap.ker P := by
    intro x hx
    apply LinearMap.mem_ker.mpr
    apply kill x
    intro i hi
    exact congrFun (LinearMap.mem_ker.mp hx) ⟨i, hi⟩
  have h := Submodule.finrank_mono le
  have b := R.finrank_range_add_finrank_ker
  have a := P.finrank_range_add_finrank_ker
  have r := Submodule.finrank_le (LinearMap.range R)
  rw [finrank_pi] at r
  omega

omit [Fintype ι] in
/-- On the shortened space, lift the local projected moves, sum them,
    then use the residual with zero projection. No sum of cut ranks. -/
theorem projected {β U W : Type*} [Fintype β]
    [AddCommGroup U] [Module ℝ U] [AddCommGroup W] [Module ℝ W]
    (R : U →ₗ[ℝ] (ι → ℝ)) (P : U →ₗ[ℝ] W) (part : ι → β)
    (kill : ∀ j, ∀ u, (∀ i, part i ≠ j → R u i = 0) → P u = 0)
    (ker : ∀ u, R u = 0 → P u = 0)
    (u : U) (z : β → U)
    (inside : ∀ j i, part i ≠ j → R (z j) i = 0)
    (sum : R u = ∑ j, R (z j)) : P u = 0 := by
  have rem : R (u - ∑ j, z j) = 0 := by rw [map_sub, map_sum, sum, sub_self]
  have h := ker _ rem
  rw [map_sub, map_sum, sum_eq_zero (fun j _ => kill j (z j) (inside j)), sub_zero] at h
  exact h

def marks (c : ι → ℝ) (f : α → ι → ℝ) (Z : Set α) : Set ι :=
  {i | 0 < c i ∧ ∃ x ∈ Z, 0 < f x i}

/-- Use all winning columns. Both charges are on the original labels. -/
theorem exclusive (c d : ι → ℝ) (f : α → ι → ℝ) (X Y : Set α)
    (hd : ∀ i, 0 ≤ d i) (hf : ∀ y i, 0 ≤ f y i)
    (tight : ∀ y ∈ Y, ∑ i, d i * f y i = 0) :
    Disjoint (marks c f Y) (marks d f X) := by
  rw [Set.disjoint_left]
  rintro i ⟨_, y, hy, pos⟩ ⟨paid, _⟩
  have le : d i * f y i ≤ ∑ j, d j * f y j :=
    single_le_sum (f := fun j => d j * f y j)
      (fun j _ => mul_nonneg (hd j) (hf y j)) (mem_univ i)
  rw [tight y hy] at le
  exact (not_lt_of_ge le) (mul_pos paid pos)

#print axioms active
#print axioms partBound
#print axioms projected
#print axioms exclusive
end
end MarkedCuts
