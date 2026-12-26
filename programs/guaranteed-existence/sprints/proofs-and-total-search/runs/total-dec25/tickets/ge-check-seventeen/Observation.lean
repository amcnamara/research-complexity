import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Real.Basic
import Mathlib.Tactic

/-! Fixed-basis transfer for a mask that can depend on the permutation.
Here c indexes coefficients of the mask and d is the correlation
of the permuted input with the output test times a basis element. -/
namespace Observation
open Finset
variable {P I : Type*} [Fintype P] [Fintype I]

theorem mask (c d : P → I → ℝ) (u : I → ℝ) (B H a : ℝ)
    (hn : (0:ℝ) < Fintype.card P) (hh : 0 ≤ H)
    (unit : ∀ p, ∑ i, c p i ^2 ≤ 1)
    (cov : ∀ i, ∑ p, d p i ^2 ≤ (Fintype.card P:ℝ)*H*u i)
    (diag : ∑ i, u i ≤ B)
    (mean : ∑ p, ∑ i, c p i*d p i = (Fintype.card P:ℝ)*a) :
    a^2 ≤ H*B := by
  have sq : ∀ p, 2*a*(∑ i, c p i*d p i) ≤ a^2 + ∑ i, d p i ^2 := by
    intro p
    calc
      _ ≤ a^2*(∑ i, c p i ^2) + ∑ i, d p i ^2 := by
        rw [mul_sum, mul_sum, ← sum_add_distrib]
        apply sum_le_sum
        intro i _
        nlinarith [sq_nonneg (a*c p i - d p i)]
      _ ≤ _ := add_le_add_right (mul_le_of_le_one_right (sq_nonneg a) (unit p)) _
  have cap : ∑ p, ∑ i, d p i ^2 ≤ (Fintype.card P:ℝ)*H*B := by
    rw [sum_comm]
    refine (sum_le_sum (fun i _ => cov i)).trans ?_
    rw [← mul_sum]
    exact mul_le_mul_of_nonneg_left diag (by positivity)
  have hs := sum_le_sum (s := univ) (fun p _ => sq p)
  rw [← mul_sum, mean, sum_add_distrib, sum_const, card_univ, nsmul_eq_mul] at hs
  apply le_of_mul_le_mul_left _ hn
  nlinarith

theorem activeRatio {R T : ℝ} {j k : ℕ}
    (r : 4 ≤ R) (large : 8 ≤ j) (few : 8*k ≤ j)
    (entry : T^2 ≤ 2*(4/(3*R))^(j-2*k)) :
    (T^2)^8 * R^(4*j) ≤ 1 := by
  have pos : 0 < R := by linarith
  have factor : (4/(3*R))^4 * R^3 ≤ 1 := by
    rw [div_pow, div_mul_eq_mul_div, div_le_iff₀ (by positivity : (0:ℝ) < (3*R)^4)]
    have hn : 0 ≤ R^3 := by positivity
    linarith [mul_le_mul_of_nonneg_right r hn]
  have hb : (T^2)^4 * R^(3*(j-2*k)) ≤ 16 := by
    calc
      _ ≤ (2*(4/(3*R))^(j-2*k))^4 * R^(3*(j-2*k)) :=
        mul_le_mul_of_nonneg_right (pow_le_pow_left₀ (sq_nonneg T) entry _) (by positivity)
      _ = 16 * ((4/(3*R))^4 * R^3)^(j-2*k) := by
        rw [mul_pow 2, pow_right_comm, pow_mul R, mul_assoc, ← mul_pow]
        norm_num
      _ ≤ _ := mul_le_of_le_one_right (by norm_num)
        (pow_le_one₀ (by positivity) factor)
  have h256 : 256 ≤ R^4 := by
    exact le_trans (by norm_num : (256:ℝ) ≤ 4^4) (pow_le_pow_left₀ (by norm_num) r _)
  have high : ((T^2)^8 * R^(4*j))*R^4 ≤ R^4 := by
    calc
      _ = (T^2)^8 * R^(4*j+4) := by ring
      _ ≤ (T^2)^8 * R^(3*(j-2*k)*2) := by
        exact mul_le_mul_of_nonneg_left (pow_le_pow_right₀ (by linarith) (by omega))
          (by positivity)
      _ = ((T^2)^4 * R^(3*(j-2*k)))^2 := by
        rw [mul_pow, ← pow_mul (T^2) 4 2, ← pow_mul R (3*(j-2*k)) 2]
      _ ≤ 16^2 := pow_le_pow_left₀ (by positivity) hb _
      _ ≤ R^4 := by norm_num; exact h256
  apply le_of_mul_le_mul_right _ (show 0 < R^4 by positivity)
  simpa using high

#print axioms mask
#print axioms activeRatio
end Observation
