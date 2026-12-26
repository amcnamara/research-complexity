import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Real.Basic
import Mathlib.Tactic
import Mathlib.Analysis.SpecialFunctions.Exp

/-! Sum the retained sign layers with the pairing discount.
A S is the layer average for the size of S, set to zero above cutoff. -/
namespace Rates
open Finset

theorem layers {I : Type*} [DecidableEq I] (T : Finset I) (A : Finset I → ℝ)
    (C G b : ℝ) (hc : 0 ≤ C) (hg : 0 ≤ G)
    (est : ∀ S ∈ T.powerset, |A S| ≤ 2*C*G^T.card*b^(2*min S.card (T \ S).card)) :
    |(∑ S ∈ T.powerset, A S)/(2:ℝ)^T.card| ≤
      4*C*(G*((1+b^2)/2))^T.card := by
  have cmp : ∀ S ∈ T.powerset,
      |A S| ≤ 2*C*G^T.card*((b^2)^S.card+(b^2)^(T \ S).card) := by
    intro S h
    refine (est S h).trans (mul_le_mul_of_nonneg_left ?_ (by positivity))
    rw [pow_mul]
    rcases le_total S.card (T \ S).card with h1 | h1
    · rw [min_eq_left h1]
      exact le_add_of_nonneg_right (by positivity)
    · rw [min_eq_right h1]
      exact le_add_of_nonneg_left (by positivity)
  have ha := prod_add (fun _ : I => b^2) (fun _ => (1:ℝ)) T
  have hd := prod_add (fun _ : I => (1:ℝ)) (fun _ => b^2) T
  simp only [prod_const, one_pow, one_mul, mul_one] at ha hd
  rw [abs_div, abs_of_pos (show (0:ℝ) < 2^T.card by positivity)]
  refine (div_le_div_of_nonneg_right
    ((abs_sum_le_sum_abs _ _).trans (sum_le_sum cmp)) (by positivity)).trans ?_
  rw [← mul_sum, sum_add_distrib, ← ha, ← hd, add_comm (b^2) 1,
    mul_pow G, div_pow]
  apply le_of_eq
  ring

theorem rate (R : ℝ) (hr : 1 ≤ R) :
    Real.exp (1/(32*R)) * ((1+(1-1/(16*R))^2)/2) ≤
      Real.exp (-(1/(64*R))) := by
  have hr0 : 0 < R := by linarith
  have eq : -(1/(64*R)) = 1/(32*R)+ -(3/(64*R)) := by ring
  rw [eq, Real.exp_add]
  apply mul_le_mul_of_nonneg_left _ (Real.exp_pos _).le
  refine le_trans ?_ (Real.add_one_le_exp _)
  have h : (1:ℝ)/(16*R) ≤ 1/16 := by
    rw [div_le_iff₀ (by positivity : (0:ℝ) < 16*R)]
    linarith
  have pos : (0:ℝ) ≤ 1/(16*R) := by positivity
  rw [show (3:ℝ)/(64*R) = (3/4)*(1/(16*R)) by ring]
  nlinarith [mul_le_mul_of_nonneg_left h pos]

theorem wide (q t : ℕ) (R : ℝ) (hr : 1 ≤ R) (ht : q ≤ t) :
    (Real.exp (1/(32*R)) * ((1+(1-1/(16*R))^2)/2))^t ≤
      Real.exp (-(q:ℝ)/(64*R)) := by
  have hr0 : 0 < R := by linarith
  refine (pow_le_pow_left₀ (by positivity) (rate R hr) t).trans ?_
  rw [← Real.exp_nat_mul, Real.exp_le_exp]
  rw [show (t:ℝ) * -(1/(64*R)) = -(t:ℝ)/(64*R) by ring]
  exact div_le_div_of_nonneg_right (neg_le_neg (by exact_mod_cast ht)) (by positivity)

theorem absorb (q n : ℕ) (hq : 10*q ≤ n) (R : ℝ) (hr : 1 ≤ R) :
    Real.exp ((q:ℝ)/(32*R)) * 2^(4*q) / 2^n ≤
      1 / Real.sqrt (2^n) := by
  have hr0 : 0 < R := by linarith
  have base : Real.exp (1/(32*R)) ≤ 2 := by
    have lo : (0:ℝ) < 1/(32*R) := by positivity
    have hi : (1:ℝ)/(32*R) ≤ 1/2 := by
      rw [div_le_iff₀ (by positivity : (0:ℝ) < 32*R)]
      linarith
    have hh := Real.add_one_le_exp (-(1/(32*R)))
    rw [Real.exp_neg] at hh
    have : (2:ℝ)⁻¹ ≤ (Real.exp (1/(32*R)))⁻¹ := by linarith
    exact (inv_le_inv₀ (by norm_num) (Real.exp_pos _)).mp this
  have est : Real.exp ((q:ℝ)/(32*R)) * 2^(4*q) ≤ Real.sqrt (2^n) := by
    rw [show (q:ℝ)/(32*R) = q*(1/(32*R)) by ring, Real.exp_nat_mul]
    refine (mul_le_mul_of_nonneg_right (pow_le_pow_left₀ (Real.exp_pos _).le base q)
      (by positivity : 0 ≤ (2:ℝ)^(4*q))).trans ?_
    rw [← pow_add, Real.le_sqrt (by positivity) (by positivity), ← pow_mul]
    exact pow_le_pow_right₀ (by norm_num) (by omega)
  rw [div_le_div_iff₀ (by positivity) (by positivity), one_mul]
  exact (mul_le_mul_of_nonneg_right est (by positivity)).trans_eq
    (Real.mul_self_sqrt (by positivity))


/-- The signed values are on split assignments. Each regular source
evaluates there by a fixed map, even if it tests many occurrence bits. -/
theorem identity {I Ω X : Type*} [Fintype I] [Fintype Ω]
    (c : I → ℝ) (f : I → X → ℝ) (push : Ω → X) (w : Ω → ℝ)
    (L H : ℝ) (pos : 0 < H)
    (one : ∀ x, ∑ i, c i * f i x = 1) (total : ∑ y, w y = 1)
    (cases : ∀ i, (∀ y, f i (push y) = 0) ∨
      |∑ y, w y * f i (push y)| ≤ L ∨ |∑ y, w y * f i (push y)| ≤ H) :
    1 / max L H ≤ ∑ i, |c i| := by
  have hp : 0 < max L H := pos.trans_le (le_max_right _ _)
  have test : ∑ i, c i * (∑ y, w y * f i (push y)) = 1 := by
    simp_rw [mul_sum]
    rw [sum_comm]
    calc
      _ = ∑ y, w y * (∑ i, c i * f i (push y)) := by
        simp_rw [mul_sum]
        exact sum_congr rfl fun y _ => sum_congr rfl fun i _ => by ring
      _ = 1 := by simp [one, total]
  rw [div_le_iff₀ hp, sum_mul]
  calc
    1 = |∑ i, c i * (∑ y, w y * f i (push y))| := by rw [test, abs_one]
    _ ≤ _ := (abs_sum_le_sum_abs _ _).trans (sum_le_sum (by
      intro i _
      rw [abs_mul]
      apply mul_le_mul_of_nonneg_left _ (abs_nonneg _)
      rcases cases i with hz | lo | hi
      · simpa [hz] using hp.le
      · exact lo.trans (le_max_left _ _)
      · exact hi.trans (le_max_right _ _)))

theorem thresholds (n : ℕ) (K : ℕ) (hk : 1 ≤ K) :
    let q := n / (32*K)
    let m := (n + (4*K - 1)) / (4*K)
    10*q ≤ n ∧ 8*q ≤ n/4 ∧ (0 < n → 4*q < m) := by
  intro q m
  have hq : q*(32*K) ≤ n := Nat.div_mul_le_self _ _
  have hs : 32*q ≤ n := by nlinarith [Nat.mul_le_mul_left q hk]
  refine ⟨by omega, by omega, fun hn => ?_⟩
  change 4*q < (n + (4*K - 1)) / (4*K)
  rw [Nat.lt_div_iff_mul_lt (by omega)]
  rw [Nat.add_sub_cancel]
  nlinarith

#print axioms identity
#print axioms thresholds

#print axioms layers
#print axioms rate
#print axioms wide
#print axioms absorb
end Rates
