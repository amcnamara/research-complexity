import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace CenteredResidual
open Finset

theorem adverse {n : ℕ} (mass loss gap : Fin n → ℝ) (M φ : ℝ)
    (one : ∑ l, mass l = 1) (contact : ∑ l, mass l * gap l = 0)
    (neg : ∑ l, mass l * loss l < 0) (base : 0 ≤ φ) :
    ∑ l, mass l * (loss l + M * gap l) < 0 ∧
    ∑ l, mass l * (loss l - φ) < 0 := by
  have scaled (l : Fin n) : mass l * (M * gap l) = M * (mass l * gap l) := by ring
  constructor
  · simp only [mul_add, scaled, sum_add_distrib, ← mul_sum, contact, mul_zero, add_zero]
    exact neg
  · simp only [mul_sub, sum_sub_distrib, ← sum_mul, one, one_mul]
    linarith

theorem active {a : ℕ} (u v : Fin a → ℝ) (hu : ∀ i, 0 ≤ u i)
    (hv : ∀ i, 0 ≤ v i) (h : ∑ i, u i * v i = 0)
    (i : Fin a) (on : 0 < u i) : v i = 0 := by
  have hz := (sum_eq_zero_iff_of_nonneg (fun j _ => mul_nonneg (hu j) (hv j))).mp h
  exact (mul_eq_zero.mp (hz i (mem_univ _))).resolve_left on.ne'

theorem paired (v x ε : ℝ) (eps : 0 < ε) (on : v = 0)
    (left : 0 ≤ v + ε*x) (right : 0 ≤ v - ε*x) : x = 0 := by
  have prod : ε*x = 0 := by linarith
  exact (mul_eq_zero.mp prod).resolve_left eps.ne'

-- Correlations have already been divided by the number of signs.
theorem spread {n : ℕ} (ν corr : Fin n → ℝ) (j : Fin n) (s : ℝ)
    (pos : 0 ≤ s) (diag : corr j = 1)
    (cross : ∀ l, l ≠ j → 4*s*|corr l| ≤ 1)
    (cancel : ∑ l, corr l * ν l = 0) :
    4*s*|ν j| ≤ ∑ l ∈ univ.erase j, |ν l| := by
  have rest : ∑ l ∈ univ.erase j, corr l * ν l = -ν j := by
    have hh := sum_erase_add _ (fun l => corr l * ν l) (mem_univ j)
    simp only [cancel, diag, one_mul] at hh
    linarith
  have ab := abs_sum_le_sum_abs (fun l => corr l * ν l) (univ.erase j)
  rw [rest, abs_neg] at ab
  refine (mul_le_mul_of_nonneg_left ab (show 0 ≤ 4*s by linarith)).trans ?_
  rw [mul_sum]
  refine sum_le_sum fun l hl => ?_
  rw [abs_mul, ← mul_assoc]
  exact (mul_le_mul_of_nonneg_right (cross l (mem_erase.mp hl).1) (abs_nonneg _)).trans
    (by rw [one_mul])

theorem count (mass bound count s : ℝ)
    (pos : 0 < bound) (strict : 4*s*bound < mass)
    (cover : mass/2 ≤ count*bound) : 2*s < count := by
  apply lt_of_mul_lt_mul_right _ pos.le
  linarith

theorem projection (N t p K : ℝ) (pos : 0 < p)
    (diag : t ≤ N*p) (bound : K^2*p^2 ≤ N*p) : K^2*t ≤ N^2 := by
  have small : K^2*p ≤ N := by
    apply le_of_mul_le_mul_right _ pos
    linarith
  have nonneg : 0 ≤ N := (mul_nonneg (sq_nonneg K) pos.le).trans small
  calc
    _ ≤ K^2*(N*p) := mul_le_mul_of_nonneg_left diag (sq_nonneg _)
    _ = N*(K^2*p) := by ring
    _ ≤ N*N := mul_le_mul_of_nonneg_left small nonneg
    _ = N^2 := by ring

#print axioms adverse
#print axioms active
#print axioms paired
#print axioms spread
#print axioms count
#print axioms projection
end CenteredResidual
