import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Module.LinearMap.Basic
import Mathlib.Algebra.Module.Pi
import Mathlib.Tactic.Abel
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace Dilution
open Finset

/-- The functions in the other tiles may depend on the common letter u
    and on every external letter v, but the private letters a integrate out. -/
theorem vanish {U A V : Type} [Fintype U] [Fintype A] [Fintype V]
    (p : U → ℝ) (r : A → ℝ) (s : V → ℝ) (g : U → A → ℝ) (f : U → V → ℝ)
    (h : ∀ u, ∑ a, r a * g u a = 0) :
    ∑ u, ∑ v, ∑ a, p u * r a * s v * g u a * f u v = 0 := by
  refine sum_eq_zero fun u _ => sum_eq_zero fun v _ => ?_
  calc
    _ = ∑ a, (p u * s v * f u v) * (r a * g u a) :=
      sum_congr rfl (fun a _ => by ring)
    _ = 0 := by rw [← mul_sum, h, mul_zero]

/-- Two different normals put every
    zero-sum direction in the sum of the two tangent spaces. -/
theorem decompose {I : Type} [Fintype I] (v z : I → ℝ)
    (L M : (I → ℝ) →ₗ[ℝ] ℝ)
    (hv : ∑ i, v i = 0) (hz : ∑ i, z i = 0)
    (ha : L z = 0) (hc : M z ≠ 0) :
    ∃ x y : I → ℝ, (∑ i, x i) = 0 ∧ (∑ i, y i) = 0 ∧
      L x = 0 ∧ M y = 0 ∧ x + y = v := by
  let t := M v / M z
  refine ⟨t • z, v - t • z, ?_, ?_, ?_, ?_, by abel⟩
  · simp only [Pi.smul_apply, smul_eq_mul, ← mul_sum, hz, mul_zero]
  · simp only [Pi.sub_apply, Pi.smul_apply, smul_eq_mul, sum_sub_distrib,
      ← mul_sum, hz, hv, mul_zero, sub_zero]
  · simp [ha]
  · rw [map_sub, map_smul, smul_eq_mul, div_mul_cancel₀ _ hc, sub_self]

/-- Separating a Gibbs tile with positive score from an almost optimal
    correction of its one-letter barycenter. -/
theorem improve (t h H₀ w₀ H₁ w₁ H₂ w₂ γ : ℝ)
    (ht : 0 < t) (hu : t < 1) (hg : 0 < γ)
    (hbase : H₀ + w₀ = h) (hgain : H₁ + w₁ = h + γ)
    (hbar : (1-t)*w₂ + t*w₁ = w₀)
    (hcost : H₂+w₂ ≥ h-t*γ/2) :
    (1-t)*H₂+t*H₁ ≥ H₀ + t*γ/2 := by
  have h0 := mul_le_mul_of_nonneg_left hcost (sub_nonneg.mpr hu.le)
  have h1 := mul_pos (mul_pos ht ht) hg
  nlinarith only [h0, h1, hbase, hbar, congrArg (fun a : ℝ => t*a) hgain]

#print axioms vanish
#print axioms decompose
#print axioms improve
end Dilution
