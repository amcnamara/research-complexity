import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace OrderSpan

open Real

/-- For (19), a and b are 1 plus the available and captured dimensions
of one local simplex. Q is q+1. The free tangent point c will give
both the linear and the logarithmic bound. -/
lemma tangent {a b c Q : ℝ} (hb : 0 < b) (hba : b ≤ a) (haQ : a ≤ Q) (hc : 0 < c) :
    a * (log c + 1) - b * c ≤ Q * log (a / b) := by
  have ha := hb.trans_le hba
  have hp := div_pos ha hb
  have low := Real.one_sub_inv_le_log_of_pos (div_pos hp hc)
  rw [Real.log_div hp.ne' hc.ne'] at low
  have cancel : a * ((a / b) / c)⁻¹ = b * c := by
    field_simp
  have upper : a * log (a / b) ≤ Q * log (a / b) := by
    apply mul_le_mul_of_nonneg_right haQ
    exact Real.log_nonneg ((one_le_div hb).mpr hba)
  have aux := mul_le_mul_of_nonneg_left low ha.le
  linarith only [aux, cancel, upper]

/-- Index the pairs of physical gates and retained selectors by s.
B bounds the captured total, L bounds the sum of log ratios from (19). -/
theorem aggregate {ι : Type*} (s : Finset ι) (a b : ι → ℝ) (Q B L : ℝ)
    (hQ : 0 ≤ Q) (hb : ∀ i ∈ s, 0 < b i)
    (hba : ∀ i ∈ s, b i ≤ a i) (haQ : ∀ i ∈ s, a i ≤ Q)
    (hB : (∑ i ∈ s, b i) ≤ B)
    (hL : (∑ i ∈ s, log (a i / b i)) ≤ L)
    (c : ℝ) (hc : 0 < c) :
    (∑ i ∈ s, a i) * (log c + 1) - B * c ≤ Q * L := by
  calc
    _ ≤ (∑ i ∈ s, a i) * (log c + 1) - (∑ i ∈ s, b i) * c :=
      sub_le_sub_left (mul_le_mul_of_nonneg_right hB hc.le) _
    _ = ∑ i ∈ s, (a i * (log c + 1) - b i * c) := by
      rw [Finset.sum_sub_distrib, Finset.sum_mul, Finset.sum_mul]
    _ ≤ ∑ i ∈ s, Q * log (a i / b i) := by
      exact Finset.sum_le_sum fun i hi => tangent (hb i hi) (hba i hi) (haQ i hi) hc
    _ = Q * ∑ i ∈ s, log (a i / b i) := (Finset.mul_sum ..).symm
    _ ≤ _ := mul_le_mul_of_nonneg_left hL hQ

/-- Evaluating the common bound at 1 and S/B gives (17), second line,
and (20), without a uniformity assumption on the menus. -/
theorem bounds {S B Q L : ℝ} (hS : 0 < S) (hB : 0 < B)
    (h : ∀ c : ℝ, 0 < c → S * (log c + 1) - B * c ≤ Q * L) :
    S - B ≤ Q * L ∧ S * log (S / B) ≤ Q * L := by
  constructor
  · simpa using h 1 one_pos
  · have cancel : B * (S / B) = S := by field_simp
    have step := h (S / B) (div_pos hS hB)
    rw [cancel] at step
    linarith only [step]

#print axioms tangent
#print axioms aggregate
#print axioms bounds

end OrderSpan
