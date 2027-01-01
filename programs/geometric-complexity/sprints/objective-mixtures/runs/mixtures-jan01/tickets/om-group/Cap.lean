import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

/-! Two changes of measure and the price of a mean hit gap. -/
namespace CapGroup
open Finset Real
noncomputable section

/-- Finite log-sum inequality, including zero cells. -/
theorem information {I : Type*} [Fintype I] (p q : I → ℝ)
    (hp : ∀ i, 0 ≤ p i) (hq : ∀ i, 0 < q i)
    (mass : ∑ i, p i = ∑ i, q i) :
    ∑ i, p i * log (q i / p i) ≤ 0 := by
  have one (i : I) : p i * log (q i / p i) ≤ q i - p i := by
    rcases (hp i).eq_or_lt with e | h
    · rw [← e, zero_mul, sub_zero]
      exact (hq i).le
    have u := mul_le_mul_of_nonneg_left
      (log_le_sub_one_of_pos (div_pos (hq i) h)) h.le
    rwa [mul_sub, mul_one, mul_div_cancel₀ _ h.ne'] at u
  refine le_trans (sum_le_sum (fun i _ => one i)) ?_
  rw [sum_sub_distrib, mass, sub_self]

/-- Absorb a selector penalty via a reference exponential moment. -/
theorem tilt {I : Type*} [Fintype I] (p q f : I → ℝ) (Z : ℝ)
    (hp : ∀ i, 0 ≤ p i) (hq : ∀ i, 0 < q i)
    (hZ : 0 < Z) (mass : ∑ i, p i = 1)
    (moment : ∑ i, q i * exp (f i) = Z) :
    (∑ i, p i * f i) ≤ log Z + ∑ i, p i * log (p i / q i) := by
  let r (i : I) := q i * exp (f i) / Z
  have pos (i : I) : 0 < r i := div_pos (mul_pos (hq i) (exp_pos _)) hZ
  have m : ∑ i, p i = ∑ i, r i := by
    simp only [r, div_eq_mul_inv, ← sum_mul, moment, mul_inv_cancel₀ hZ.ne', mass]
  have eq (i : I) : p i * log (r i / p i) =
      p i*f i - p i*log Z - p i*log (p i/q i) := by
    rcases (hp i).eq_or_lt with e | h
    · simp only [← e, zero_mul, sub_zero]
    rw [log_div (pos i).ne' h.ne', log_div h.ne' (hq i).ne']
    dsimp only [r]
    rw [log_div (mul_pos (hq i) (exp_pos _)).ne' hZ.ne',
      log_mul (hq i).ne' (exp_pos _).ne', log_exp]
    ring
  have result := information p r hp pos m
  simp only [eq, sum_sub_distrib, ← sum_mul, mass, one_mul] at result
  linarith

/-- Average a family of comparison prices. Let p_i be the weighted mass
    of disjoint successes, q_i the weighted mass of hit successes, and
    u_i the reference weight of a threshold. No lower bound on p_i. -/
theorem comparisons {I : Type*} [Fintype I] (p q u : I → ℝ)
    (hp : ∀ i, 0 ≤ p i) (hu : ∀ i, 0 < u i)
    (M N b C A B : ℝ) (hm : 0 < M) (hb : 0 < b) (hc : 0 < C)
    (mass : ∑ i, p i = M) (hit : ∑ i, q i = N) (size : ∑ i, u i = b)
    (charge : ∀ i, A*(p i-q i)-B*p i ≤ p i*log (C*u i/p i)) :
    A*(M-N)-B*M ≤ M*log (C*b/M) := by
  let ref (i : I) := u i*M/b
  have pos (i : I) : 0 < ref i := div_pos (mul_pos (hu i) hm) hb
  have m : ∑ i, p i = ∑ i, ref i := by
    simp only [ref, div_eq_mul_inv, ← sum_mul, size, mass]
    field_simp
  have eq (i : I) : p i*log (C*u i/p i) =
      p i*log (ref i/p i) + p i*log (C*b/M) := by
    rcases (hp i).eq_or_lt with e | h
    · simp only [← e, zero_mul, zero_add]
    rw [← mul_add, ← log_mul (div_pos (pos i) h).ne' (div_pos (mul_pos hc hb) hm).ne']
    congr 2
    dsimp only [ref]
    field_simp
    ring
  have price := sum_le_sum (s := univ) (fun i _ => charge i)
  simp only [eq, sum_sub_distrib, sum_add_distrib, ← sum_mul, ← mul_sum, mass, hit] at price
  linarith [information p ref hp pos m]

#print axioms information
#print axioms tilt
#print axioms comparisons
end
end CapGroup
