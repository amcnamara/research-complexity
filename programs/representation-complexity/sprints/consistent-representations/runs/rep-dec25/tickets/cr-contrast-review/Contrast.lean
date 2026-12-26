import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Finite algebra for the review of the fixed-contrast bound.
The series estimates supply the nonnegative p's below. The orthogonal
rows and diagonal coefficients in the second part come from the state
decomposition. No positivity or rank hypothesis on source tensors here. -/
namespace ContrastCheck
open Finset

variable {I J : Type}

/-- A majorant for an arbitrary number of factors. -/
theorem productEstimate (s : Finset I) (p : I → ℝ) (hp : ∀ i, 0 ≤ p i) :
    (1 - ∑ i ∈ s, p i) * (∏ i ∈ s, (1 + p i)) ≤ 1 := by
  classical
  induction s using Finset.induction_on with
  | empty => simp
  | @insert i s hi ih =>
    rw [sum_insert hi, prod_insert hi, ← mul_assoc]
    have hs : 0 ≤ ∑ j ∈ s, p j := sum_nonneg fun j _ => hp j
    have hc : (1 - (p i + ∑ j ∈ s, p j)) * (1 + p i) ≤ 1 - ∑ j ∈ s, p j := by
      linarith only [mul_nonneg (hp i) hs, sq_nonneg (p i)]
    have hprod : 0 ≤ ∏ j ∈ s, (1 + p j) :=
      prod_nonneg fun j _ => add_nonneg zero_le_one (hp j)
    exact (mul_le_mul_of_nonneg_right hc hprod).trans ih

variable [Fintype I] [Fintype J]

theorem oneVertex (p : I → ℝ) (hp : ∀ i, 0 ≤ p i) (mass : ∑ i, p i ≤ 16) :
    ∏ i, (1 + p i / 35) ≤ 2 := by
  have he := productEstimate univ (fun i => p i / 35)
    (fun i => div_nonneg (hp i) (by norm_num))
  have hd : (∑ i, p i / 35) = (∑ i, p i) / 35 := by
    simp_rw [div_eq_mul_inv, sum_mul]
  rw [hd] at he
  have hf : 1 / 2 ≤ 1 - (∑ i, p i) / 35 := by linarith
  have hn : 0 ≤ ∏ i, (1 + p i / 35) := prod_nonneg fun i _ =>
    add_nonneg zero_le_one (div_nonneg (hp i) (by norm_num))
  linarith [(mul_le_mul_of_nonneg_right hf hn).trans he]

/-- For a stack indexed by I, T lists all retained rows at once. -/
def applyRows (T : J → I → ℝ) (v : I → ℝ) (j : J) : ℝ := ∑ i, T j i * v i
def liftRows (T : J → I → ℝ) (y : J → ℝ) (i : I) : ℝ := ∑ j, y j * T j i

theorem transpose (T : J → I → ℝ) (v : I → ℝ) (y : J → ℝ) :
    ∑ i, liftRows T y i * v i = ∑ j, y j * applyRows T v j := by
  unfold liftRows applyRows
  simp_rw [sum_mul, mul_sum, mul_assoc]
  rw [sum_comm]

variable [DecidableEq J]

theorem compressLift (T : J → I → ℝ)
    (orth : ∀ j k, ∑ i, T j i * T k i = if k = j then 1 else 0)
    (y : J → ℝ) (j : J) : applyRows T (liftRows T y) j = y j := by
  unfold applyRows liftRows
  simp_rw [mul_sum, mul_left_comm (T j _) (y _)]
  rw [sum_comm]
  simp_rw [← mul_sum, orth]
  simp

/-- Exhibit the entire projection loss. No premise about the length
of the image and no assumption of disjoint rows within a state. -/
theorem residual (T : J → I → ℝ)
    (orth : ∀ j k, ∑ i, T j i * T k i = if k = j then 1 else 0)
    (v : I → ℝ) :
    ∑ i, (v i - liftRows T (applyRows T v) i)^2 =
    (∑ i, (v i)^2) - ∑ j, (applyRows T v j)^2 := by
  let y := applyRows T v
  have he (i : I) : (v i - liftRows T y i)^2 =
      (v i)^2 - 2 * (liftRows T y i * v i) + liftRows T y i * liftRows T y i := by ring
  change (∑ i, (v i - liftRows T y i)^2) = _ - ∑ j, (y j)^2
  simp_rw [he, sum_add_distrib, sum_sub_distrib, ← mul_sum]
  rw [transpose T v y, transpose T (liftRows T y) y]
  simp_rw [compressLift T orth, ← sq]
  dsimp [y]
  ring

/-- The zeros of d may discard rejected pairs. q gives an optional
common contraction of the rows at the root. Each summand on the
left is the square of a linear function of the original stack. -/
theorem loss (T : J → I → ℝ)
    (orth : ∀ j k, ∑ i, T j i * T k i = if k = j then 1 else 0)
    (x d s : I → ℝ) (hd : ∀ i, (d i)^2 + (s i)^2 = 1)
    (q c : ℝ) (hq : q^2 + c^2 = 1) :
    let v := fun i => d i * x i
    let y := applyRows T v
    (∑ i, (s i * x i)^2) + (∑ i, (v i - liftRows T y i)^2) +
      (∑ j, (c * y j)^2) = (∑ i, (x i)^2) - ∑ j, (q * y j)^2 := by
  intro v y
  have a : (∑ i, (v i)^2) + (∑ i, (s i * x i)^2) = ∑ i, (x i)^2 := by
    rw [← sum_add_distrib]
    refine sum_congr rfl fun i _ => ?_
    unfold v
    rw [mul_pow, mul_pow, ← add_mul, hd, one_mul]
  have b : (∑ j, (q * y j)^2) + (∑ j, (c * y j)^2) = ∑ j, (y j)^2 := by
    rw [← sum_add_distrib]
    refine sum_congr rfl fun j _ => ?_
    rw [mul_pow, mul_pow, ← add_mul, hq, one_mul]
  have r : (∑ i, (v i - liftRows T y i)^2) = (∑ i, (v i)^2) - ∑ j, (y j)^2 :=
    residual T orth v
  linarith

#print axioms productEstimate
#print axioms oneVertex
#print axioms transpose
#print axioms compressLift
#print axioms residual
#print axioms loss
end ContrastCheck
