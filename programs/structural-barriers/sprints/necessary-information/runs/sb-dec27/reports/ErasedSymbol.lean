import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.BilinearMap
import Mathlib.Tactic.Linarith

/-! The quadratic estimate behind the test with a hidden coordinate. -/
namespace ErasedSymbol
variable {E : Type*} [AddCommGroup E] [Module ℝ E]

theorem energy (B : E →ₗ[ℝ] E →ₗ[ℝ] ℝ) (T : E →ₗ[ℝ] E)
    (adj : ∀ x y, B (T x) y = B x (T y))
    (bound : ∀ x, B x (T x) ≤ B x x) (f : E) :
    9 * B (f - (4/3 : ℝ) • T f) (T (f - (4/3 : ℝ) • T f)) ≤ B f f := by
  have h := bound (f - (4 : ℝ) • T f)
  simp only [map_sub, map_smul, LinearMap.sub_apply, LinearMap.smul_apply,
    smul_eq_mul] at h ⊢
  linarith only [h, adj f f, adj f (T f)]

theorem exclude_five (p r e mass : ℝ) (hp : 2/3 ≤ p)
    (he : e ≤ 1/64) (hr : r ≤ 1/3 + 2*e/3)
    (hscore : p - 4*r/3 ≤ (mass-1/3)/2) (hcs : mass^2 ≤ 5/9) :
    False := by
  have h : 3/4 ≤ mass := by linarith
  nlinarith

#print axioms energy
#print axioms exclude_five
end ErasedSymbol
