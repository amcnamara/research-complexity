import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Module
import Mathlib.Algebra.Module.LinearMap.Basic
import Mathlib.Algebra.BigOperators.Module
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Push
import Mathlib.Tactic.Choose
open Finset

/-! One simultaneous repair gives a private lift at the common signed
    input unless a physical inequality strictly orders the columns.
    Include the homogenizing coordinate in O and in the projection. -/
namespace CouplingCheck
variable {V O E : Type*}
  [AddCommGroup V] [Module ℝ V] [AddCommGroup O] [Module ℝ O]
  [AddCommGroup E] [Module ℝ E]
variable {I Z : Type*} [Fintype I]

def feasible (eqs : V →ₗ[ℝ] E) (a : I → V →ₗ[ℝ] ℝ) (v : V) : Prop :=
  eqs v = 0 ∧ ∀ i, 0 ≤ a i v

/-- All scores are evaluated on the original, fixed column lifts.
    No nonemptiness assumption on the physical inequality index I. -/
theorem lift_or_order
    (obs : V →ₗ[ℝ] O) (eqs : V →ₗ[ℝ] E) (a : I → V →ₗ[ℝ] ℝ)
    (P : Z → V) (cols : ∀ z, feasible eqs a (P z))
    (y : Z) (tight : Z → Prop) (Q : O) (K : ℝ) (large : 1 < K)
    (repair : ∀ z : I → Z, (∀ i, tight (z i)) →
      ∃ R, feasible eqs a R ∧
        K • obs R + (∑ i, obs (P (z i))) - obs (P y) =
        (K + Fintype.card I - 1) • Q) :
    (∃ v, feasible eqs a v ∧ obs v = Q) ∨
      ∃ i, ∀ z, tight z → a i (P z) < a i (P y) := by
  classical
  by_cases win : ∃ i, ∀ z, tight z → a i (P z) < a i (P y)
  · exact Or.inr win
  push_neg at win
  choose z ht hge using win
  obtain ⟨R, hR, hQ⟩ := repair z ht
  have pos : 0 < K + (Fintype.card I : ℝ) - 1 := by
    linarith [Nat.cast_nonneg (α := ℝ) (Fintype.card I)]
  left
  refine ⟨(K + (Fintype.card I : ℝ) - 1)⁻¹ •
    (K • R + (∑ i, P (z i)) - P y), ⟨?_, ?_⟩, ?_⟩
  · simp only [map_smul, map_sub, map_add, map_sum, hR.1, fun u => (cols u).1,
      smul_zero, sum_const_zero, add_zero, sub_zero]
  · intro i
    simp only [map_smul, map_sub, map_add, map_sum, smul_eq_mul]
    apply mul_nonneg (inv_nonneg.mpr pos.le)
    have hsum := single_le_sum (f := fun j => a i (P (z j)))
      (fun j _ => (cols (z j)).2 i) (mem_univ i)
    exact sub_nonneg.mpr ((hge i).trans (hsum.trans
      (le_add_of_nonneg_left (mul_nonneg (by linarith) (hR.2 i)))))
  · simp only [map_smul, map_sub, map_add, map_sum]
    rw [hQ, inv_smul_smul₀ pos.ne']

/-- The same affine rule, including its offset, on the fixed mass slice.
    q is the unscaled signed measure. Only the scaled argument is read. -/
theorem affine_repair {M : Type*} [AddCommGroup M] [Module ℝ M]
    (U : M →ₗ[ℝ] O) (b : O) (q y : M) (z : I → M) (K : ℝ) :
    let n : ℝ := Fintype.card I
    let R := (K + n - 1) • q + y - ∑ i, z i
    K • (b + U R) + (∑ i, (b + U (K • z i))) - (b + U (K • y)) =
    (K + n - 1) • (b + U (K • q)) := by
  dsimp only
  simp only [map_smul, map_add, map_sub, map_sum, sum_add_distrib, sum_const,
    card_univ, ← smul_sum]
  rw [← Nat.cast_smul_eq_nsmul ℝ]
  module

/-- Each competitor fits the same reserve at a nondeficient atom. -/
theorem funded (K q y : ℝ) (z : I → ℝ) (hq : 0 ≤ q) (hy : 0 ≤ y)
    (h : (∑ i, z i) ≤ (K-1)*q) :
    0 ≤ (K + Fintype.card I - 1) * q + y - ∑ i, z i := by
  linarith [mul_nonneg (Nat.cast_nonneg (α := ℝ) (Fintype.card I)) hq]

/-- At the unique negative atom all competitors vanish. -/
theorem deficit (K y : ℝ) (z : I → ℝ) (hk : 1 < K)
    (hc : (Fintype.card I : ℝ) ≤ K) (hy : 4*K ≤ y) (hz : ∀ i, z i = 0) :
    0 ≤ (K + Fintype.card I - 1) * (-1) + y - ∑ i, z i := by
  simp only [hz, sum_const_zero]
  linarith

#print axioms affine_repair
#print axioms funded
#print axioms deficit
#print axioms lift_or_order
end CouplingCheck
