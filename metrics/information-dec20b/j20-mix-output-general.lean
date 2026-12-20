import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp

namespace GeneralOutput

/-- A uniform positive matching probability and a summable failure bound
give a log loss independent of interval length. -/
theorem stepLoss {x b d : ℝ} (hb : 0 < b) (hx : b ≤ x)
    (hd : 0 ≤ d) (hl : 1 - d ≤ x) : -(d / b) ≤ Real.log x := by
  have hp : 0 < x := hb.trans_le hx
  have h := Real.log_le_sub_one_of_pos (inv_pos.mpr hp)
  rw [Real.log_inv] at h
  have h' : x⁻¹ - 1 ≤ d / b := by
    calc
      _ = (1 - x) / x := by field_simp
      _ ≤ d / x := div_le_div_of_nonneg_right (by linarith) hp.le
      _ ≤ d / b := div_le_div_of_nonneg_left hd hb hx
  linarith

theorem matchBound {ι : Type*} (s : Finset ι) (p d : ι → ℝ) {b D : ℝ}
    (hb : 0 < b) (hp : ∀ i ∈ s, b ≤ p i) (hd : ∀ i ∈ s, 0 ≤ d i)
    (hl : ∀ i ∈ s, 1 - d i ≤ p i) (hs : ∑ i ∈ s, d i ≤ D) :
    Real.exp (-(D / b)) ≤ ∏ i ∈ s, p i := by
  have pos : ∀ i ∈ s, 0 < p i := fun i hi => hb.trans_le (hp i hi)
  apply (Real.le_log_iff_exp_le (Finset.prod_pos pos)).mp
  rw [Real.log_prod s p (fun i hi => (pos i hi).ne')]
  calc
    _ ≤ -((∑ i ∈ s, d i) / b) := neg_le_neg (div_le_div_of_nonneg_right hs hb.le)
    _ = ∑ i ∈ s, -(d i / b) := by simp only [Finset.sum_neg_distrib, div_eq_mul_inv, Finset.sum_mul]
    _ ≤ _ := Finset.sum_le_sum (fun i hi => stepLoss hb (hp i hi) (hd i hi) (hl i hi))

#print axioms stepLoss
#print axioms matchBound
end GeneralOutput
