import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Algebra.Module.Prod
import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.Span.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic

namespace SurvivingInteractions
open Finset

/-- Simultaneous replay. A combination with zero load cancels every
possible choice of the common replacement slopes. -/
theorem cancel {G P : Type} [Fintype P]
    (rows : Finset G) (a f : G → ℝ) (z : G → P → ℝ) (s : P → ℝ)
    (load : ∀ j, ∑ g ∈ rows, a g * z g j = 0)
    (valid : ∀ g ∈ rows, f g + ∑ j, z g j * s j = 0) :
    ∑ g ∈ rows, a g * f g = 0 := by
  have tot := sum_eq_zero (s := rows) (f := fun g => a g * (f g + ∑ j, z g j * s j))
    (fun g hg => by dsimp; rw [valid g hg, mul_zero])
  simp only [mul_add, mul_sum, ← mul_assoc, sum_add_distrib] at tot
  have aux : (∑ g ∈ rows, ∑ j, a g * z g j * s j) = 0 := by
    rw [sum_comm]
    exact sum_eq_zero fun j _ => by rw [← sum_mul, load j, zero_mul]
  rwa [aux, add_zero] at tot

/-- Inside one pair of tiles a row may erase any selected columns of
that pair while preserving its raw part. Earlier columns are untouched. -/
theorem reset {P X : Type} [DecidableEq P] [AddCommGroup X] [Module ℝ X]
    (A : Finset P) (S : Submodule ℝ (X × (P → ℝ))) (x : X) (z y : P → ℝ)
    (source : (x,z) ∈ S) (agree : ∀ j ∉ A, y j = z j)
    (units : ∀ j ∈ A, ((0 : X),fun i => if i = j then (1:ℝ) else 0) ∈ S) :
    (x,y) ∈ S := by
  let e : P → X × (P → ℝ) := fun j => (0,fun i => if i = j then 1 else 0)
  have mem : (x,z) + ∑ j ∈ A, (y j - z j) • e j ∈ S :=
    S.add_mem source (S.sum_mem fun j hj => S.smul_mem _ (units j hj))
  have eq : (x,z) + ∑ j ∈ A, (y j - z j) • e j = (x,y) := by
    apply Prod.ext
    · simp [Prod.fst_sum, e]
    · funext i
      by_cases hi : i ∈ A
      · simp [Prod.snd_sum, sum_apply, e, hi]
      · simp [Prod.snd_sum, sum_apply, e, hi, agree i hi]
  rwa [eq] at mem

#print axioms cancel
#print axioms reset
end SurvivingInteractions
