import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Local identities for the vector-polynomial argument on rejected columns. -/
namespace LiftReweight
noncomputable section
open Finset

variable {I J X : Type} [Fintype I] [Fintype J]

/-- Pair of characters S and S ∪ {i}, evaluated where x_i = t.
Weight a goes on S and b on the larger set, with coefficients p and q. -/
theorem flip_terms (t z a b p q : ℝ) (sign : t ^ 2 = 1) :
    (a * q * z + b * p * (t*z)) - t * (a * p * z + b * q * (t*z)) =
      (a - b) * z * (q - t*p) := by
  have h : -b*q*z*(t^2-1) = 0 := by rw [sign]; ring
  linarith

/-- Cauchy bound for one of the two term families, with both the
Walsh set and component included in the index. -/
theorem energy (a e m : I → ℝ) (unit : ∑ i, (a i)^2 ≤ 1) :
    (∑ i, a i * (e i * m i))^2 ≤ ∑ i, (e i)^2 * (m i)^2 := by
  have h := sum_mul_sq_le_sq_mul_sq univ a (fun i => e i * m i)
  simp_rw [mul_pow] at h
  exact h.trans (mul_le_of_le_one_left
    (sum_nonneg fun i _ => mul_nonneg (sq_nonneg _) (sq_nonneg _)) unit)

/-- The selected normalized tensor changes by appending the new vector
and dividing by its squared norm. Contracting recovers its predecessor. -/
theorem cancel_block (q : J → ℝ) (z : ℝ)
    (hn : ∑ j, (q j)^2 ≠ 0) :
    ∑ j, q j * (z * q j / (∑ k, (q k)^2)) = z := by
  have eqn (j : J) : q j * (z * q j / (∑ k, (q k)^2)) =
      z * (q j)^2 / (∑ k, (q k)^2) := by ring
  simp_rw [eqn, div_eq_mul_inv, ← sum_mul, ← mul_sum]
  simpa only [div_eq_mul_inv] using mul_div_cancel_right₀ z hn

/-- A single append. The hypotheses say Q = A P and u = adjoint A v.
No coefficient bound or independence is used in the identity. -/
theorem change (A : J → I → X → ℝ) (P u : I → X → ℝ) (Q v : J → X → ℝ)
    (W : (X → ℝ) → X → ℝ)
    (forward : ∀ j y, Q j y = ∑ i, A j i y * P i y)
    (back : ∀ i y, u i y = ∑ j, A j i y * v j y) (x : X) :
    (∑ j, v j x * W (Q j) x) - (∑ i, u i x * W (P i) x) =
    ∑ j, v j x * (W (fun y => ∑ i, A j i y * P i y) x -
      ∑ i, A j i x * W (P i) x) := by
  have fs (j : J) : Q j = fun y => ∑ i, A j i y * P i y := funext (forward j)
  simp_rw [fs, back, mul_sub, sum_sub_distrib, sum_mul, mul_sum]
  congr 1
  rw [sum_comm]
  exact sum_congr rfl fun _ _ => sum_congr rfl fun _ _ => by ring

/-- Three zero live-edge energies on a square cannot have an extension
with zero energy on those edges at a mask separating the endpoints. -/
theorem mask_conflict (a b c d : ℝ) (start : a = 0) (last : d = 1)
    (ab : (a-b)^2 ≤ 0) (bc : (b-c)^2 ≤ 0) (cd : (c-d)^2 ≤ 0) : False := by
  have eqn (s t : ℝ) (h : (s-t)^2 ≤ 0) : s = t := by
    exact sub_eq_zero.mp (sq_eq_zero_iff.mp (le_antisymm h (sq_nonneg _)))
  linarith [eqn a b ab, eqn b c bc, eqn c d cd]

#print axioms flip_terms
#print axioms energy
#print axioms cancel_block
#print axioms change
#print axioms mask_conflict
end
end LiftReweight
