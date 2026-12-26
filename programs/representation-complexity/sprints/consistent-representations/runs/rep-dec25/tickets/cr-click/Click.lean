import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.GCongr

/-!
The divergence and work estimates for two threshold-one Poisson observations.
Natural logs, with nonzero pool means. A pool with no active sites contributes
zero at both endpoints of the comparison.
-/

namespace Click
open Real Finset

/-- Directed divergence for the two binary alphabets, with first argument
the probability of a zero. -/
noncomputable def kl (p q : ℝ) : ℝ :=
  p * log (p / q) + (1-p) * log ((1-p)/(1-q))

theorem odds (a b : ℝ) (ha : 0 < a) (hb : 0 < b) :
    kl (exp (-a)) (exp (-b)) + kl (exp (-b)) (exp (-a)) =
      (exp (-a) - exp (-b)) *
        (b-a + log ((1-exp (-b))/(1-exp (-a)))) := by
  have ra : 0 < 1 - exp (-a) := sub_pos.mpr (exp_lt_one_iff.mpr (by linarith))
  have rb : 0 < 1 - exp (-b) := sub_pos.mpr (exp_lt_one_iff.mpr (by linarith))
  unfold kl
  rw [log_div (exp_pos _).ne' (exp_pos _).ne', log_exp, log_exp,
      log_div (exp_pos _).ne' (exp_pos _).ne', log_exp, log_exp,
      log_div ra.ne' rb.ne', log_div rb.ne' ra.ne']
  ring

private theorem drop (a b : ℝ) :
    exp (-a) - exp (-b) ≤ exp (-a) * (b-a) := by
  have h := mul_le_mul_of_nonneg_left (add_one_le_exp (a-b)) (exp_pos (-a)).le
  rw [← exp_add, show -a + (a-b) = -b by ring] at h
  linarith

/-- Equation (5). The smaller intensity is a. -/
theorem saturation (a b : ℝ) (ha : 0 < a) (hab : a ≤ b) :
    kl (exp (-a)) (exp (-b)) + kl (exp (-b)) (exp (-a)) ≤
      (b-a)^2 / (exp a - 1) := by
  have hb := lt_of_lt_of_le ha hab
  have ra : 0 < 1 - exp (-a) := sub_pos.mpr (exp_lt_one_iff.mpr (by linarith))
  have rb : 0 < 1 - exp (-b) := sub_pos.mpr (exp_lt_one_iff.mpr (by linarith))
  have d : 0 ≤ exp (-a) - exp (-b) := sub_nonneg.mpr (exp_le_exp.mpr (neg_le_neg hab))
  have u : 0 ≤ b-a := sub_nonneg.mpr hab
  rw [odds a b ha hb]
  have z := log_le_sub_one_of_pos (div_pos rb ra)
  have z' : b-a + log ((1-exp (-b))/(1-exp (-a))) ≤ (b-a)/(1-exp (-a)) := by
    refine le_trans (add_le_add_left z _) ?_
    field_simp
    apply (div_le_div_iff_of_pos_right ra).mpr
    linarith [drop a b]
  calc
    _ ≤ (exp (-a) - exp (-b)) * ((b-a)/(1-exp (-a))) :=
      mul_le_mul_of_nonneg_left z' d
    _ ≤ (exp (-a) * (b-a)) * ((b-a)/(1-exp (-a))) :=
      mul_le_mul_of_nonneg_right (drop a b) (div_nonneg u ra.le)
    _ = (b-a)^2 / (exp a - 1) := by
      have hp : 0 < exp a - 1 := sub_pos.mpr (one_lt_exp_iff.mpr ha)
      have h : (exp a - 1) * exp (-a) = 1 - exp (-a) := by
        rw [sub_mul, ← exp_add, add_neg_cancel, exp_zero, one_mul]
      apply (eq_div_iff hp.ne').mpr
      calc
        _ = ((exp a - 1) * exp (-a)) * ((b-a)/(1-exp (-a))) * (b-a) := by ring
        _ = _ := by rw [h, mul_div_cancel₀ _ ra.ne', sq]

/-- One denominator controls linear and quadratic charges at once. -/
theorem both (a : ℝ) (ha : 0 ≤ a) : a + a^2/4 ≤ exp a - 1 := by
  have h := add_one_le_exp (a/2)
  have p := pow_le_pow_left₀ (show 0 ≤ a/2+1 by positivity) h 2
  rw [sq (exp (a/2)), ← exp_add, add_halves] at p
  nlinarith

/-- Saturation applies to a single mask simultaneously for all sign flips.
a is a common lower bound on intensity per active site, s is a bound on
per-site variation, and m is a bound on sites from one pair of cells. The
comparison endpoints may already be sorted separately for each sign. -/
theorem mask {ι : Type*} [Fintype ι] (u w k : ι → ℝ) (a s m : ℝ)
    (ha : 0 < a) (hK : 0 < ∑ i, k i)
    (hk : ∀ i, 0 ≤ k i) (hm : ∀ i, k i ≤ m)
    (hu : ∀ i, (∑ j, k j)*a ≤ u i)
    (hw : ∀ i, u i ≤ w i) (hd : ∀ i, w i - u i ≤ k i*s) :
    (∑ i, (kl (exp (-u i)) (exp (-w i)) + kl (exp (-w i)) (exp (-u i)))) ≤
      min (4 * s^2 / a^2) (m * s^2 / a) := by
  let K := ∑ i, k i
  have hKa : 0 < K*a := mul_pos hK ha
  let D := exp (K*a) - 1
  have hD : 0 < D := sub_pos.mpr (one_lt_exp_iff.mpr hKa)
  have h₁ : K*a ≤ D := by
    unfold D
    linarith [add_one_le_exp (K*a)]
  have h₂ : (K*a)^2 ≤ 4*D := by
    unfold D
    linarith [both (K*a) hKa.le]
  have terms (i : ι) :
      kl (exp (-u i)) (exp (-w i)) + kl (exp (-w i)) (exp (-u i)) ≤
        (k i)^2 * s^2 / D := by
    have mono : D ≤ exp (u i) - 1 := by unfold D; gcongr; exact hu i
    have diff := pow_le_pow_left₀ (sub_nonneg.mpr (hw i)) (hd i) 2
    rw [mul_pow] at diff
    exact (saturation _ _ (hKa.trans_le (hu i)) (hw i)).trans
      (div_le_div₀ (by positivity) diff hD mono)
  have cheap (r : ℝ) (h : ∀ i, k i ≤ r) :
      (∑ i, (k i)^2 * s^2 / D) ≤ r * K * s^2 / D := by
    simp only [div_eq_mul_inv, ← sum_mul]
    rw [← div_eq_mul_inv, ← div_eq_mul_inv]
    apply div_le_div_of_nonneg_right _ hD.le
    apply mul_le_mul_of_nonneg_right _ (sq_nonneg _)
    unfold K
    rw [mul_sum]
    exact sum_le_sum (fun i _ => by rw [sq]; exact mul_le_mul_of_nonneg_right (h i) (hk i))
  refine (sum_le_sum (s := univ) (fun i _ => terms i)).trans (le_min ?_ ?_)
  · refine (cheap K (fun i => single_le_sum (fun j _ => hk j) (mem_univ i))).trans ?_
    rw [div_le_div_iff₀ hD (sq_pos_of_pos ha)]
    nlinarith only [mul_le_mul_of_nonneg_right h₂ (sq_nonneg s)]
  · have hm' : 0 ≤ m := by
      by_contra bad
      exact (not_le_of_gt hK) (sum_nonpos fun i _ => (hm i).trans (lt_of_not_ge bad).le)
    refine (cheap m hm).trans ?_
    rw [div_le_div_iff₀ hD ha]
    nlinarith only [mul_le_mul_of_nonneg_left h₁ (mul_nonneg hm' (sq_nonneg s))]

/-- Expected work weighted by the early stopping probability in (1). -/
theorem stop (m z : ℝ) (hm : 0 ≤ m) (hz : 0 ≤ z) :
    m * exp (2*z) * exp (-3*z) ≤ m := by
  rw [mul_assoc, ← exp_add]
  exact mul_le_of_le_one_right hm (exp_le_one_iff.mpr (by linarith))

#print axioms mask
#print axioms stop

#print axioms odds
#print axioms saturation
#print axioms both
end Click
