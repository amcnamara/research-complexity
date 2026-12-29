import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-!
The factors may be indexed by both halves of the falling denominator.
The interpolated quantity in recover is the squared norm, multiplied
by the squared product of the denominator and its reflection.
-/
namespace Reflect
open Finset

theorem reflected {ι : Type*} (s : Finset ι) (c d : ι → ℝ)
    (lo : ∀ i ∈ s, 0 ≤ c i - d i) (hi : ∀ i ∈ s, 0 ≤ c i + d i) :
    (∏ i ∈ s, (c i - d i)) * (∏ i ∈ s, (c i + d i)) ≤ (∏ i ∈ s, c i)^2 := by
  rw [← prod_mul_distrib, ← prod_pow]
  exact prod_le_prod (fun i h => mul_nonneg (lo i h) (hi i h))
    (fun i _ => by nlinarith [sq_nonneg (d i)])

noncomputable def ratio (h : ℕ) : ℝ :=
  ∏ i ∈ range h, ((2*(i:ℝ)+1)/(2*(i:ℝ)+2))

theorem central (h : ℕ) : ((h:ℝ)+1) * ratio h ^ 2 ≤ 1 := by
  induction h with
  | zero => simp [ratio]
  | succ h ih =>
    have step : ((h:ℝ)+2) * ((2*(h:ℝ)+1)/(2*(h:ℝ)+2))^2 ≤ (h:ℝ)+1 := by
      rw [div_pow, ← mul_div_assoc]
      apply (div_le_iff₀ (by positivity : 0 < (2*(h:ℝ)+2)^2)).mpr
      nlinarith [(show 0 ≤ (h:ℝ) by positivity)]
    have eq : ratio (h+1) = ratio h * ((2*(h:ℝ)+1)/(2*(h:ℝ)+2)) := by
      simp only [ratio, prod_range_succ]
    rw [eq, Nat.cast_succ, mul_pow]
    calc
      _ = ((h:ℝ)+2)*((2*(h:ℝ)+1)/(2*(h:ℝ)+2))^2 * ratio h ^ 2 := by ring
      _ ≤ _ := (mul_le_mul_of_nonneg_right step (sq_nonneg _)).trans ih

theorem recover {ι : Type*} (s : Finset ι) (w b x : ι → ℝ) (y B L C : ℝ)
    (pos : 0 < B) (mass : ∑ i ∈ s, |w i| ≤ L)
    (factor : ∀ i ∈ s, 0 ≤ b i ∧ b i ≤ B^2)
    (node : ∀ i ∈ s, |x i| ≤ C^2)
    (interp : y * B^4 = ∑ i ∈ s, w i * (x i * b i ^ 2)) :
    y ≤ L * C^2 := by
  apply le_of_mul_le_mul_right _ (by positivity : 0 < B^4)
  rw [interp]
  calc
    _ ≤ ∑ i ∈ s, |w i| * (C^2 * B^4) := by
      refine sum_le_sum fun i hi => ?_
      apply (le_abs_self _).trans
      rw [abs_mul, abs_mul, abs_of_nonneg (sq_nonneg (b i))]
      refine mul_le_mul_of_nonneg_left (mul_le_mul (node i hi) ?_ (sq_nonneg _) (sq_nonneg _))
        (abs_nonneg _)
      rw [show B^4 = (B^2)^2 by ring]
      exact pow_le_pow_left₀ (factor i hi).1 (factor i hi).2 _
    _ ≤ _ := by
      rw [← sum_mul, mul_assoc L]
      exact mul_le_mul_of_nonneg_right mass (by positivity)

#print axioms reflected
#print axioms central
#print axioms recover
end Reflect
