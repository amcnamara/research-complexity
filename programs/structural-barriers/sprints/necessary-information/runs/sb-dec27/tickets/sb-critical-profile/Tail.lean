import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.NormNum

namespace SpatialTail
open Finset Real

variable {n : ℕ}
abbrev Cube (n : ℕ) := Fin n → Bool

def r (x y : Cube n) := (univ.filter fun i => x i ≠ y i).card

theorem generating (z : ℝ) (x : Cube n) :
    (∑ y, z ^ r x y) = (1+z)^n := by
  let f := fun (i : Fin n) (b : Bool) => if x i ≠ b then z else (1 : ℝ)
  have one (i : Fin n) : (∑ b, f i b) = 1+z := by
    cases h : x i <;> simp [f, h, Fintype.sum_bool, add_comm]
  calc
    _ = ∑ y : Cube n, ∏ i, f i (y i) := by
      refine sum_congr rfl fun y _ => ?_
      rw [r, ← prod_const, prod_filter]
    _ = ∏ i, ∑ b, f i b := (Fintype.prod_sum (κ := fun _ : Fin n => Bool) f).symm
    _ = _ := by simp only [one, prod_const, card_univ, Fintype.card_fin]

def far (t : ℝ) (d : ℕ) (x y : Cube n) : ℝ :=
  if d < r x y then t ^ r x y else 0

theorem weighted (t : ℝ) (d : ℕ) (x : Cube n) :
    4^d * (∑ y, (far t d x y)^2) ≤ (1+4*t^2)^n := by
  rw [← generating (4*t^2) x, mul_sum]
  refine sum_le_sum fun y _ => ?_
  unfold far
  split
  next h =>
    rw [mul_pow, ← pow_mul, ← pow_mul, Nat.mul_comm 2]
    exact mul_le_mul_of_nonneg_right (pow_le_pow_right₀ (by norm_num) h.le)
      (by rw [pow_mul]; positivity)
  next => simp only [ne_eq, OfNat.ofNat_ne_zero, not_false_eq_true, zero_pow, mul_zero]
          positivity

theorem small (t : ℝ) (d : ℕ) (h : 8*n*t^2 ≤ (d : ℝ)) :
    (1+4*t^2)^n ≤ (2 : ℝ)^d := by
  have half : (1:ℝ)/2 ≤ log 2 := by
    have hi := log_le_sub_one_of_pos (by norm_num : (0:ℝ) < 2⁻¹)
    rw [log_inv] at hi
    linarith
  rw [← log_le_log_iff (by positivity) (by positivity), log_pow, log_pow]
  have basic := log_le_sub_one_of_pos (by positivity : (0:ℝ) < 1+4*t^2)
  linarith [mul_le_mul_of_nonneg_left basic (Nat.cast_nonneg (α := ℝ) n),
    mul_le_mul_of_nonneg_left half (Nat.cast_nonneg (α := ℝ) d)]

/- An alternative to summing a binomial tail term by term. -/
theorem bound (t : ℝ) (d : ℕ) (x : Cube n) (h : 8*n*t^2 ≤ (d : ℝ)) :
    (∑ y, (far t d x y)^2) ≤ 1 / 2^d := by
  apply (le_div_iff₀ (by positivity : (0 : ℝ) < 2^d)).mpr
  apply le_of_mul_le_mul_right _ (by positivity : (0 : ℝ) < 2^d)
  rw [mul_assoc, ← mul_pow, show (2:ℝ)*2 = 4 by norm_num, one_mul, mul_comm]
  exact (weighted t d x).trans (small t d h)

#print axioms generating
#print axioms weighted
#print axioms small
#print axioms bound
end SpatialTail
