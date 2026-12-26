import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Empty-column weights and the half-interval comparison. The parameter a
is the surplus minus one, so there is no zero or negative denominator. -/

namespace BoardIntegral

open Finset intervalIntegral

noncomputable def cost (a n : ℕ) : ℝ :=
  ∫ u in (0:ℝ)..1, u^a * (2-u)^n

noncomputable def weight (a k : ℕ) : ℝ :=
  ∫ u in (0:ℝ)..1, u^a * (u-1)^k

variable {H : Type*}

private theorem subsets (S : Finset H) (x : ℝ) :
    ∑ T ∈ S.powerset, x^T.card = (1+x)^S.card := by
  simpa [add_comm] using sum_pow_mul_eq_add_pow x 1 S

/-- Summing over subsets of the actual empty columns inverts the surplus plus
their count. This includes the empty family of empty columns. -/
theorem inverse (a : ℕ) (Z : Finset H) :
    ∑ T ∈ Z.powerset, weight a T.card = 1 / (a+1+(Z.card:ℝ)) := by
  unfold weight
  rw [← integral_finset_sum (f := fun T : Finset H => fun u : ℝ => u^a * (u-1)^T.card)
    (fun _ _ => (by fun_prop : Continuous _).intervalIntegrable _ _)]
  simp_rw [← mul_sum, subsets, show ∀ u : ℝ, 1+(u-1) = u by intro; ring, ← pow_add]
  rw [integral_pow]
  simp only [one_pow, zero_pow (Nat.succ_ne_zero _), sub_zero, Nat.cast_add]
  ring

/-- Bound the absolute sum of the multiplier on all subsets, before removing
inconsistent terms. -/
theorem price (a : ℕ) (S : Finset H) :
    ∑ T ∈ S.powerset, |weight a T.card| ≤ cost a S.card := by
  calc
    _ ≤ ∑ T ∈ S.powerset, ∫ u in (0:ℝ)..1, |u^a * (u-1)^T.card| :=
      sum_le_sum fun _ _ => abs_integral_le_integral_abs zero_le_one
    _ = _ := by
      rw [← integral_finset_sum (f := fun T : Finset H => fun u : ℝ => |u^a * (u-1)^T.card|)
        (fun _ _ => (by fun_prop : Continuous _).intervalIntegrable _ _)]
      apply integral_congr
      intro u hu
      rw [Set.uIcc_of_le zero_le_one] at hu
      simp only [abs_mul, abs_pow, abs_of_nonneg hu.1, abs_of_nonpos (sub_nonpos.mpr hu.2)]
      rw [← mul_sum, subsets, show 1 + -(u-1) = 2-u by ring]

/-- The cost is at least 1/d at every aspect ratio. -/
theorem floor (a n : ℕ) : 1 / ((a:ℝ)+1) ≤ cost a n := by
  have h : (∫ u in (0:ℝ)..1, u^a) = 1 / ((a:ℝ)+1) := by simp
  rw [← h]
  apply integral_mono_on zero_le_one
    ((by fun_prop : Continuous _).intervalIntegrable _ _)
    ((by fun_prop : Continuous _).intervalIntegrable _ _)
  intro u hu
  exact le_mul_of_one_le_right (pow_nonneg hu.1 _) (one_le_pow₀ (by linarith [hu.2]))

/-- At 3n rows and n holes the cost is at most 1/n. -/
theorem cap (n : ℕ) (hn : 0 < n) : cost (2*n-1) n ≤ 1/(n:ℝ) := by
  have h : (∫ u in (0:ℝ)..1, u^(n-1)) = 1 / (n:ℝ) := by
    rw [integral_pow, Nat.sub_add_cancel hn, ← Nat.cast_succ, show (n-1).succ = n by omega]
    simp [hn.ne']
  rw [← h]
  apply integral_mono_on zero_le_one
    ((by fun_prop : Continuous _).intervalIntegrable _ _)
    ((by fun_prop : Continuous _).intervalIntegrable _ _)
  intro u hu
  rw [show 2*n-1 = n-1+n by omega, pow_add, mul_assoc, ← mul_pow]
  exact mul_le_of_le_one_right (pow_nonneg hu.1 _)
    (pow_le_one₀ (mul_nonneg hu.1 (by linarith [hu.2])) (by nlinarith [sq_nonneg (u-1)]))

/-- The exact mass estimate after summing the partial matching expansion. -/
theorem half (a n : ℕ) {r : ℝ} (hr : 1/2 ≤ r) (hr' : r ≤ 1) :
    cost a n / 2^(a+n+1) ≤ ∫ u in (0:ℝ)..r, u^a * (1-u)^n := by
  let f := fun u : ℝ => u^a * (1-u)^n
  have hc : Continuous f := by unfold f; fun_prop
  have he : (∫ u in (0:ℝ)..1, f (u/2)) = cost a n / 2^(a+n) := by
    rw [cost, ← integral_div]
    apply integral_congr
    intro u _
    dsimp only [f]
    rw [show 1-u/2 = (2-u)/2 by ring, div_pow, div_pow, pow_add, div_mul_div_comm]
  rw [integral_comp_div f (by norm_num : (2 : ℝ) ≠ 0), zero_div, smul_eq_mul] at he
  have hi : cost a n / 2^(a+n+1) = ∫ u in (0:ℝ)..1/2, f u := by
    rw [pow_succ, ← div_div, ← he]
    ring
  rw [hi]
  have hn : 0 ≤ ∫ u in ((1:ℝ)/2)..r, f u := by
    apply integral_nonneg hr
    intro u hu
    exact mul_nonneg (pow_nonneg (by linarith [hu.1]) _)
      (pow_nonneg (sub_nonneg.mpr (hu.2.trans hr')) _)
  exact (le_add_of_nonneg_right hn).trans_eq (integral_add_adjacent_intervals
    (hc.intervalIntegrable 0 (1/2)) (hc.intervalIntegrable (1/2) r))

#print axioms inverse
#print axioms price
#print axioms floor
#print axioms cap
#print axioms half

end BoardIntegral
