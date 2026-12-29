import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Face sums. I indexes occupied record classes, J indexes output coordinates.
Weights can be signed, since the parity signs are applied before grouping. -/
namespace ControlFaces
open Finset
open scoped Classical
noncomputable section

variable {I J : Type} [Fintype I] [Fintype J]

theorem square (x : I → ℝ) :
    (∑ i, x i)^2 ≤ (Fintype.card I:ℝ)*∑ i, x i^2 := by
  have h : ∑ i, ∑ j, 2*x i*x j ≤ ∑ i, ∑ j, (x i ^ 2 + x j ^ 2) := by
    refine sum_le_sum fun i _ => sum_le_sum fun j _ => ?_
    nlinarith [sq_nonneg (x i-x j)]
  simp_rw [← mul_sum, sum_add_distrib, sum_const, card_univ, nsmul_eq_mul] at h
  rw [← sum_mul, ← mul_sum, ← mul_sum] at h
  linarith

theorem group (a : I → ℝ) (v : I → J → ℝ)
    (unit : ∀ i, ∑ j, v i j ^ 2 ≤ 1) :
    ∑ j, (∑ i, a i * v i j)^2 ≤ (Fintype.card I:ℝ)*∑ i, a i ^ 2 := by
  calc
    _ ≤ ∑ j, (Fintype.card I:ℝ)*∑ i, (a i*v i j)^2 :=
      sum_le_sum fun _ _ => square _
    _ = (Fintype.card I:ℝ)*∑ i, a i ^ 2 * ∑ j, v i j ^ 2 := by
      rw [← mul_sum, sum_comm]
      simp_rw [mul_pow, mul_sum]
    _ ≤ _ := by
      apply mul_le_mul_of_nonneg_left _ (by simp)
      refine sum_le_sum fun i _ => ?_
      simpa using mul_le_mul_of_nonneg_left (unit i) (sq_nonneg (a i))

omit [Fintype J] in
theorem transfer (good : I → Prop) (w u : I → ℝ) (A c : ℝ)
    (nonneg : ∀ i, 0 ≤ w i) (h : ∀ i, 0 ≤ u i)
    (mass : 1/2 ≤ ∑ i, if good i then w i else 0)
    (hg : ∀ i, good i → A ≤ c*u i) (ha : 0 ≤ A) (hc : 0 ≤ c) :
    A ≤ 2*c*∑ i, w i*u i := by
  have e : (∑ i, if good i then w i else 0)*A ≤ c*∑ i, w i*u i := by
    rw [sum_mul, mul_sum]
    refine sum_le_sum fun i _ => ?_
    by_cases p : good i
    · simp only [p,if_true]
      linarith [mul_le_mul_of_nonneg_left (hg i p) (nonneg i)]
    · simp only [p, if_false, zero_mul]
      exact mul_nonneg hc (mul_nonneg (nonneg _) (h _))
  linarith [mul_le_mul_of_nonneg_right mass ha]

/-- Level multiplicities turn the moment into a tail estimate. -/
theorem project (weight energy : I → ℝ) (hi : I → Prop) (L U : ℝ)
    (pos : ∀ i, 0 ≤ weight i) (nn : ∀ i, 0 ≤ energy i)
    (top : ∀ i, hi i → L ≤ weight i)
    (bound : ∑ i, weight i * energy i ≤ U) :
    L*(∑ i, if hi i then energy i else 0) ≤ U := by
  refine le_trans ?_ bound
  rw [mul_sum]
  refine sum_le_sum fun i _ => ?_
  by_cases p : hi i
  · simpa [p] using mul_le_mul_of_nonneg_right (top i p) (nn i)
  · simp only [p, if_false, mul_zero]
    exact mul_nonneg (pos i) (nn i)

/-- The two-sided comparison uses just one input norm and one product norm.
No transfer is needed for the high-degree part of a true history. -/
theorem layer (actual old errTrue low jump tail errCube : ℝ)
    (a : actual ≤ old + errTrue + low)
    (b : low ≤ jump + errCube + tail)
    (j : jump ≤ tail) :
    actual ≤ old + errTrue + errCube + 2*tail := by linarith

#print axioms square
#print axioms group
#print axioms transfer
#print axioms project
#print axioms layer
end
end ControlFaces
