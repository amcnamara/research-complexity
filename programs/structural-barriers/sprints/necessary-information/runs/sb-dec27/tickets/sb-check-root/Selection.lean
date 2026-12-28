import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/-!
One tape after conditioning on the shared flag. Use a direct sum of squares
on the joint distribution. The gate may use any subset of the four labels
at each extended observer. The row and column laws need no independence.
-/
namespace Selection
open Finset
noncomputable section
variable {U V : Type*} [Fintype U] [Fintype V]

theorem scalar (x y z w : ℝ) :
    (3*y-4*w)^2 ≤ x^2 + (x-y)*(-10*y+8*w) + (y-z)*(8*x-16*z) +
      (z-w)*(24*y-32*w) := by
  nlinarith only [sq_nonneg (x-4*z-y+4*w)]

theorem cancelCol (p : U → V → ℝ) (x : U → ℝ) (y c : V → ℝ)
    (h : ∀ v, ∑ u, p u v * (x u - y v) = 0) :
    ∑ u, ∑ v, p u v * ((x u-y v)*c v) = 0 := by
  rw [sum_comm]
  simp only [← mul_assoc, ← sum_mul, h, zero_mul, sum_const_zero]

theorem cancelRow (p : U → V → ℝ) (y : V → ℝ) (z c : U → ℝ)
    (h : ∀ u, ∑ v, p u v * (y v - z u) = 0) :
    ∑ u, ∑ v, p u v * ((y v-z u)*c u) = 0 := by
  simp only [← mul_assoc, ← sum_mul, h, zero_mul, sum_const_zero]

/-- Squared norm contraction, first for one label only. -/
theorem contraction (p : U → V → ℝ) (hp : ∀ u v, 0 ≤ p u v)
    (x z : U → ℝ) (y w : V → ℝ)
    (h₁ : ∀ v, ∑ u, p u v * (x u - y v) = 0)
    (h₂ : ∀ u, ∑ v, p u v * (y v - z u) = 0)
    (h₃ : ∀ v, ∑ u, p u v * (z u - w v) = 0) :
    ∑ u, ∑ v, p u v * (3*y v - 4*w v)^2 ≤ ∑ u, ∑ v, p u v * (x u)^2 := by
  have bound := sum_le_sum (s := univ) (fun u _ =>
    sum_le_sum (s := univ) (fun v _ =>
      mul_le_mul_of_nonneg_left (scalar (x u) (y v) (z u) (w v)) (hp u v)))
  simp only [mul_add, sum_add_distrib] at bound
  -- Restore the three residual coefficients after distribution.
  have hA := cancelCol p x y (fun v => -10*y v+8*w v) h₁
  have hB := cancelRow p y z (fun u => 8*x u-16*z u) h₂
  have hC := cancelCol p z w (fun v => 24*y v-32*w v) h₃
  simp only [mul_add, sum_add_distrib] at hA hB hC
  linarith only [bound, hA, hB, hC]

theorem entry (y w : ℝ) (a : Bool) :
    6 * (if a then y - (4/3)*w else 0) ≤ (3*y-4*w) + (3*y-4*w)^2 + 1/4 := by
  cases a
  · simp only [Bool.false_eq_true, if_false]
    nlinarith only [sq_nonneg (3*y-4*w+1/2)]
  · simp only [if_true]
    nlinarith only [sq_nonneg (3*y-4*w-1/2)]

theorem column (y w : Fin 4 → ℝ) (a : Fin 4 → Bool)
    (hy : ∑ i, y i = 1) (hw : ∑ i, w i = 1) :
    6 * (∑ i, if a i then y i - (4/3)*w i else 0) ≤
      ∑ i, (3*y i-4*w i)^2 := by
  have h := sum_le_sum (s := univ) (fun i _ => entry (y i) (w i) (a i))
  simp only [← mul_sum, sum_add_distrib, sum_sub_distrib, hy, hw,
    sum_const, card_univ, Fintype.card_fin, nsmul_eq_mul] at h
  norm_num at h
  linarith only [h]

theorem swapLabels (p : U → V → ℝ) (f : U → V → Fin 4 → ℝ) :
    ∑ u, ∑ v, p u v * (∑ i, f u v i) = ∑ i, ∑ u, ∑ v, p u v * f u v i := by
  simp only [mul_sum]
  symm
  rw [sum_comm]
  exact sum_congr rfl (fun u _ => sum_comm)

/-- The one-hot x has squared norm one. The three residual equations
express y = E[x|V], z = E[y|U], w = E[z|V]. This bounds the difference
of the two acceptance probabilities with the second multiplied by 4/3. -/
theorem selected (p : U → V → ℝ) (hp : ∀ u v, 0 ≤ p u v)
    (mass : ∑ u, ∑ v, p u v = 1)
    (x z : U → Fin 4 → ℝ) (y w : V → Fin 4 → ℝ)
    (hx : ∀ u, ∑ i, (x u i)^2 = 1) (hy : ∀ v, ∑ i, y v i = 1)
    (hw : ∀ v, ∑ i, w v i = 1)
    (h₁ : ∀ i v, ∑ u, p u v * (x u i - y v i) = 0)
    (h₂ : ∀ i u, ∑ v, p u v * (y v i - z u i) = 0)
    (h₃ : ∀ i v, ∑ u, p u v * (z u i - w v i) = 0)
    (a : V → Fin 4 → Bool) :
    ∑ u, ∑ v, p u v * (∑ i, if a v i then y v i - (4/3)*w v i else 0) ≤ 1/6 := by
  have step : ∑ u, ∑ v, p u v * (∑ i, (3*y v i - 4*w v i)^2) ≤
      ∑ u, ∑ v, p u v * (∑ i, (x u i)^2) := by
    rw [swapLabels p (fun _ v i => (3*y v i - 4*w v i)^2),
        swapLabels p (fun u _ i => (x u i)^2)]
    exact sum_le_sum (fun i _ => contraction p hp
      (fun u => x u i) (fun u => z u i) (fun v => y v i) (fun v => w v i)
      (h₁ i) (h₂ i) (h₃ i))
  simp only [hx, mul_one, mass] at step
  have c := sum_le_sum (s := univ) (fun u _ => sum_le_sum (s := univ) (fun v _ =>
    mul_le_mul_of_nonneg_left (column (y v) (w v) (a v) (hy v) (hw v)) (hp u v)))
  simp only [mul_left_comm (p _ _) (6 : ℝ), ← mul_sum] at c
  linarith only [step, c]

#print axioms contraction
#print axioms column
#print axioms selected
end
end Selection
