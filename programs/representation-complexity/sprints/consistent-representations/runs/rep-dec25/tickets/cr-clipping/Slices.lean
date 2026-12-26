import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.Algebra.Order.BigOperators.Ring.Finset

/-! The support and counting argument in spaces.md. The independent
columns and the covering of each column by central slices are inputs. -/
namespace SliceObstruction
open Finset

variable {X I T : Type*} [Fintype X] [DecidableEq X] [Fintype I] [Fintype T]

theorem defect (V : Submodule ℝ (X → ℝ)) (S : Finset X)
    (h : ∀ f ∈ V, (∀ x ∉ S, f x = 0) → f = 0) :
    S.card ≤ Fintype.card X - Module.finrank ℝ V := by
  let L : V →ₗ[ℝ] (↥(Sᶜ : Finset X) → ℝ) :=
    { toFun := fun f x => f.1 x.1
      map_add' := fun _ _ => rfl
      map_smul' := fun _ _ => rfl }
  have inj : Function.Injective L := by
    intro f g he
    apply Subtype.ext
    apply sub_eq_zero.mp
    apply h _ (V.sub_mem f.2 g.2)
    intro x hx
    exact sub_eq_zero.mpr (congrFun he ⟨x, mem_compl.mpr hx⟩)
  have hdim := LinearMap.finrank_le_finrank_of_injective inj
  rw [Module.finrank_pi, Fintype.card_coe, card_compl] at hdim
  have := S.card_le_univ
  omega

theorem count (V : Submodule ℝ (X → ℝ)) (P : Finset X) (slice : T → Finset X)
    (b : ℕ) (cover : ∀ x ∈ P, #{t | x ∈ slice t} = b)
    (no : ∀ t, ∀ f ∈ V, (∀ x ∉ P ∩ slice t, f x = 0) → f = 0) :
    P.card * b ≤ Fintype.card T * (Fintype.card X - Module.finrank ℝ V) := by
  calc
    P.card * b = ∑ x ∈ P, ∑ t : T, if x ∈ slice t then 1 else (0 : ℕ) := by
      rw [← smul_eq_mul, ← sum_const]
      apply sum_congr rfl
      intro x hx
      rw [← sum_filter]
      simp [cover x hx]
    _ = ∑ t : T, (P ∩ slice t).card := by
      rw [sum_comm]
      apply sum_congr rfl
      intro t _
      rw [← sum_filter]
      simp [filter_mem_eq_inter]
    _ ≤ ∑ _t : T, (Fintype.card X - Module.finrank ℝ V) :=
      sum_le_sum fun t _ => defect V _ (no t)
    _ = _ := by simp

theorem blocks (V : Submodule ℝ (X → ℝ)) (P : I → Finset X)
    (slice : I → T → Finset X) (b : ℕ)
    (size : Fintype.card X ≤ ∑ i, (P i).card)
    (cover : ∀ i, ∀ x ∈ P i, #{t | x ∈ slice i t} = b)
    (no : ∀ i t, ∀ f ∈ V, (∀ x ∉ P i ∩ slice i t, f x = 0) → f = 0) :
    Fintype.card X * b ≤ Fintype.card I *
      (Fintype.card T * (Fintype.card X - Module.finrank ℝ V)) := by
  refine (Nat.mul_le_mul_right b size).trans ?_
  rw [sum_mul]
  have h := sum_le_sum (s := univ) fun i _ => count V (P i) (slice i) b (cover i) (no i)
  simpa using h

theorem nine (d : ℕ) (bound : 65536 * 126 ≤ 2 * (256 * d)) :
    126^2 < d := by omega

#print axioms defect
#print axioms count
#print axioms blocks
#print axioms nine
end SliceObstruction
