import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Abel

namespace IncidentPairs
open Module Finset

variable {X U V : Type} [AddCommGroup X] [AddCommGroup U] [AddCommGroup V]
  [Module ℝ X] [Module ℝ U] [Module ℝ V]

/-- A proposed lift on the tied gates need not invert the new raw map.
    A right inverse on its image repairs the lift by one common map. -/
theorem repair (A : U →ₗ[ℝ] X) (J : X →ₗ[ℝ] U)
    (ok : ∀ u, A (J (A u)) = A u) (P : V →ₗ[ℝ] U) (S : X →ₗ[ℝ] V) :
    ∃ R : X →ₗ[ℝ] U, (∀ u, A (R (A u)) = A u) ∧
      ∀ v, P v - R (A (P v)) =
        ((LinearMap.id : U →ₗ[ℝ] U) - J.comp A) (P (v - S (A (P v)))) := by
  let C := P.comp S
  refine ⟨C + J - J.comp (A.comp C), ?_, ?_⟩
  · intro u
    simp only [LinearMap.sub_apply, LinearMap.add_apply, LinearMap.comp_apply,
      map_sub, map_add, ok]
    abel
  · intro v
    simp only [C, LinearMap.sub_apply, LinearMap.add_apply, LinearMap.comp_apply,
      LinearMap.id_apply, map_sub]
    abel

/-- Pure extra-coordinate columns force the entire last block to vanish
    in the kernel, even if the through columns also involve that block. -/
theorem test_kernel (M : X →ₗ[ℝ] U) (Z : V →ₗ[ℝ] U)
    (x : X) (y : U) (z : V) :
    (y - M x + Z z, z) = (0,0) ↔ (x,y,z) = (x,M x,0) := by
  simp only [Prod.mk.injEq, true_and]
  constructor
  · rintro ⟨h, rfl⟩
    simp only [map_zero, add_zero, sub_eq_zero] at h
    exact ⟨h, rfl⟩
  · rintro ⟨rfl, rfl⟩
    simp

/-- On a common span, matching the distinguishing cells suffices. -/
theorem unique_map {Y : Type} [AddCommGroup Y] [Module ℝ Y]
    (M N : X →ₗ[ℝ] U) (V₀ : Submodule ℝ U) (read : U →ₗ[ℝ] Y)
    (dif : ∀ x, M x - N x ∈ V₀)
    (sep : ∀ u ∈ V₀, read u = 0 → u = 0)
    (same : ∀ x, read (M x) = read (N x)) :
    M = N := by
  ext x
  exact sub_eq_zero.mp (sep _ (dif x) (by rw [map_sub, same, sub_self]))

/-- The subset upper inequalities amount to taking the sum of
    pointwise minima. -/
theorem subsets {ι : Type} (I : Finset ι) (a b : ι → ℝ) (w : ℝ) :
    (∀ s : ι → Prop, ∀ [_inst : DecidablePred s],
      w ≤ ∑ i ∈ I, if s i then a i else b i) ↔
      w ≤ ∑ i ∈ I, min (a i) (b i) := by
  classical
  constructor
  · intro h
    simpa only [min_def] using h (fun i => a i ≤ b i)
  · intro h s _ds
    exact le_trans h (sum_le_sum fun i _ => by
      split
      · exact min_le_left _ _
      · exact min_le_right _ _)

#print axioms repair
#print axioms test_kernel
#print axioms unique_map
#print axioms subsets
end IncidentPairs
