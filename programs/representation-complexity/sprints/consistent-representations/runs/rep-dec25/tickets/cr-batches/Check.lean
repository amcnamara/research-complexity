import Mathlib.MeasureTheory.Measure.Haar.NormedSpace
import Mathlib.Analysis.SpecialFunctions.Log.Basic

open Finset
namespace Batches

/-- One summand of a finite relative entropy. -/
noncomputable def atom (p q : ℝ) := p * Real.log (p/q)

/-- Compare q with an unnormalised tilt q * exp(u) on one atom. -/
theorem atom_tilt {p q : ℝ} (hp : 0 ≤ p) (hq : 0 ≤ q) (hac : q = 0 → p = 0)
    (u : ℝ) :
    p * u + p - q * Real.exp u ≤ atom p q := by
  rcases hp.eq_or_lt with h|h
  · rw [← h]
    simp only [atom, zero_mul, zero_add, zero_sub]
    exact neg_nonpos.mpr (mul_nonneg hq (Real.exp_pos _).le)
  have hq' : 0 < q := lt_of_le_of_ne hq (fun z => h.ne' (hac z.symm))
  have a := mul_le_mul_of_nonneg_left (Real.log_le_sub_one_of_pos
    (show 0 < q * Real.exp u / p by positivity)) hp
  rw [Real.log_div (by positivity) h.ne', Real.log_mul hq'.ne' (by positivity),
    Real.log_exp, mul_sub p _ 1, mul_div_cancel₀ _ h.ne'] at a
  unfold atom
  rw [Real.log_div h.ne' hq'.ne']
  linarith

/-- Binary event lower bound at any threshold t with q ≤ exp(-t). -/
theorem event_bound {p q t : ℝ} (hp : p ∈ Set.Icc (0 : ℝ) 1)
    (hq : q ∈ Set.Icc (0 : ℝ) 1) (h0 : q = 0 → p = 0) (h1 : q = 1 → p = 1)
    (ht : q * Real.exp t ≤ 1) :
    p*t - Real.log 2 ≤ atom p q + atom (1-p) (1-q) := by
  have a := atom_tilt hp.1 hq.1 h0 (t - Real.log 2)
  have b := atom_tilt (sub_nonneg.mpr hp.2) (sub_nonneg.mpr hq.2)
    (fun h => sub_eq_zero.mpr (h1 (sub_eq_zero.mp h).symm).symm) (-Real.log 2)
  rw [Real.exp_sub, Real.exp_log (by norm_num : (0 : ℝ) < 2)] at a
  rw [Real.exp_neg, Real.exp_log (by norm_num : (0 : ℝ) < 2)] at b
  linarith [hq.1]

/-- The same inequality controls the final exact decision and each list
    passed back in the multibatch argument. D dominates the divergence
    after projecting one batch to the list inclusion event. -/
theorem list_bound {I : Type} [Fintype I] (p q D : I → ℝ) {t δ c : ℝ}
    (ht : 0 ≤ t) (hc : 0 < c) (hcut : c ≤ δ*t - Real.log 2)
    (hp : ∀ i, p i ∈ Set.Icc (0 : ℝ) 1) (hq : ∀ i, q i ∈ Set.Icc (0 : ℝ) 1)
    (h0 : ∀ i, q i = 0 → p i = 0) (h1 : ∀ i, q i = 1 → p i = 1)
    (hD : ∀ i, 0 ≤ D i)
    (proj : ∀ i, atom (p i) (q i) + atom (1-p i) (1-q i) ≤ D i) :
    ((univ.filter (fun i => δ ≤ p i)).card : ℝ) ≤
      (∑ i, q i) * Real.exp t + (∑ i, D i) / c := by
  have step (i : I) :
      (if δ ≤ p i then (1 : ℝ) else 0) ≤ q i * Real.exp t + D i / c := by
    have hn := mul_nonneg (hq i).1 (Real.exp_pos t).le
    have hd := div_nonneg (hD i) hc.le
    split
    next hi =>
      rcases le_total (q i * Real.exp t) 1 with hj | hj
      · have a := (event_bound (hp i) (hq i) (h0 i) (h1 i) hj).trans (proj i)
        have b := mul_le_mul_of_nonneg_right hi ht
        have dc : 1 ≤ D i / c := (one_le_div hc).mpr (by linarith)
        exact dc.trans (le_add_of_nonneg_left hn)
      · exact hj.trans (le_add_of_nonneg_right hd)
    next => exact add_nonneg hn hd
  rw [sum_mul, sum_div, ← sum_add_distrib]
  have h := sum_le_sum (s := univ) fun i _ => step i
  simpa only [← sum_filter, sum_const, nsmul_eq_mul, mul_one] using h

/-- A high overall success probability gives high coverage by the preceding
    list even when the true deletion index has nonuniform posterior weights. -/
theorem coverage {I : Type} [Fintype I] (w p : I → ℝ) {δ : ℝ}
    (hw : ∀ i, 0 ≤ w i) (h1 : ∑ i, w i = 1) (hp : ∀ i, p i ≤ 1) :
    ∑ i, w i * p i ≤ δ + (1-δ) * ∑ i ∈ univ.filter (fun i => δ ≤ p i), w i := by
  have pt (i : I) : w i * p i ≤ w i * δ +
      (1-δ) * (if δ ≤ p i then w i else 0) := by
    split
    · nlinarith [mul_le_mul_of_nonneg_left (hp i) (hw i)]
    next h =>
      rw [mul_zero, add_zero]
      exact mul_le_mul_of_nonneg_left (not_le.mp h).le (hw i)
  have h := sum_le_sum (s := univ) fun i _ => pt i
  rw [sum_add_distrib, ← sum_mul, h1, one_mul, ← mul_sum, ← sum_filter] at h
  exact h

#print axioms event_bound
#print axioms list_bound
#print axioms coverage

/-- Here p is the coverage probability, q is the mean list fraction under
    the independent comparison, and b is the first batch information budget. -/
theorem list_fraction {p q b : ℝ} (hp : p ∈ Set.Icc (0 : ℝ) 1)
    (hq : q ∈ Set.Icc (0 : ℝ) 1) (h0 : q = 0 → p = 0) (h1 : q = 1 → p = 1)
    (cov : 1/2 ≤ p)
    (first : atom p q + atom (1-p) (1-q) ≤ b) :
    Real.exp (-2*b)/4 ≤ q := by
  have pos : 0 < q := lt_of_le_of_ne hq.1 (fun h => by linarith [h0 h.symm])
  have ht : 0 ≤ -Real.log q := neg_nonneg.mpr (Real.log_nonpos pos.le hq.2)
  have htq : q * Real.exp (-Real.log q) ≤ 1 := by
    rw [Real.exp_neg, Real.exp_log pos, mul_inv_cancel₀ pos.ne']
  have h := (event_bound hp hq h0 h1 htq).trans first
  have hi : -2*b ≤ Real.log q + (Real.log 2 + Real.log 2) := by
    linarith [mul_le_mul_of_nonneg_right cov ht]
  have h' := Real.exp_le_exp.mpr hi
  rw [Real.exp_add, Real.exp_add, Real.exp_log pos, Real.exp_log (by norm_num)] at h'
  linarith

#print axioms list_fraction

end Batches
