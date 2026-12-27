import Mathlib.Data.Complex.Exponential
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! The deterministic finite inequalities in the adaptive converse.
    Each outcome is a complete acquisition history, including the coins. -/

namespace NoisyReport
open Finset

variable {ι Ω : Type}

lemma score_le (s : Finset ι) (b : ι → ℝ) (h₀ : ∀ i ∈ s, 0 ≤ b i)
    (h₁ : ∀ i ∈ s, b i ≤ 1) {i : ι} (hi : i ∈ s) :
    ∏ j ∈ s, b j ≤ b i := by
  classical
  rw [← mul_prod_erase s b hi]
  apply mul_le_of_le_one_right (h₀ i hi)
  exact prod_le_one (fun j hj => h₀ j (mem_of_mem_erase hj))
    (fun j hj => h₁ j (mem_of_mem_erase hj))

/-- Product times the sum of defects is at most the product defect. -/
lemma defect (s : Finset ι) (b : ι → ℝ) (h₀ : ∀ i ∈ s, 0 ≤ b i)
    (h₁ : ∀ i ∈ s, b i ≤ 1) :
    (∏ i ∈ s, b i) * (∑ i ∈ s, (1 - b i)) ≤ 1 - ∏ i ∈ s, b i := by
  classical
  induction s using Finset.induction_on with
  | empty => simp
  | @insert a s ha ih =>
    have a₀ := h₀ a (mem_insert_self a s)
    have a₁ := h₁ a (mem_insert_self a s)
    have old₀ (i) (hi : i ∈ s) := h₀ i (mem_insert_of_mem hi)
    have old₁ (i) (hi : i ∈ s) := h₁ i (mem_insert_of_mem hi)
    have h := mul_le_mul_of_nonneg_left (ih old₀ old₁) a₀
    have p := mul_le_of_le_one_left (prod_nonneg old₀) a₁
    have u := mul_le_mul_of_nonneg_right (p.trans (prod_le_one old₀ old₁))
      (sub_nonneg.mpr a₁)
    rw [prod_insert ha, sum_insert ha]
    linarith only [h, u]

/-- If a history has score B, it receives a weight proportional to B.
    The cost c is computed on the original law. -/
lemma weighted (t : Finset Ω) (w B l : Ω → ℝ) (c : ℝ)
    (hw : ∀ z ∈ t, 0 ≤ w z) (hB : ∀ z ∈ t, 0 ≤ B z) (hc : 0 ≤ c)
    (hbias : 1/3 ≤ ∑ z ∈ t, w z * B z)
    (hcost : (∑ z ∈ t, w z * B z * l z) ≤ c) :
    Real.exp (-3*c) / 3 ≤ ∑ z ∈ t, w z * B z * Real.exp (-l z) := by
  have lower := mul_le_mul_of_nonneg_left hbias
    (show (0:ℝ) ≤ 1 + 3*c by linarith)
  have step : (1:ℝ)/3 ≤ (1 + 3*c) * (∑ z ∈ t, w z * B z) -
      ∑ z ∈ t, w z * B z * l z := by
    linarith only [lower, hcost]
  have aux := mul_le_mul_of_nonneg_right step (Real.exp_pos (-3*c)).le
  rw [mul_sum, ← sum_sub_distrib, sum_mul] at aux
  rw [show Real.exp (-3*c) / 3 = 1/3 * Real.exp (-3*c) by ring]
  refine aux.trans (sum_le_sum fun z hz => ?_)
  have tangent := Real.add_one_le_exp (3*c - l z)
  have h := mul_le_mul_of_nonneg_right tangent (Real.exp_pos (-3*c)).le
  rw [← Real.exp_add, show 3*c - l z + -3*c = -l z by ring] at h
  have g := mul_le_mul_of_nonneg_left h (mul_nonneg (hw z hz) (hB z hz))
  linarith only [g]

/-- Abstract allocation for *any* one of the late questions s.
    The transcript weights w, absolute log odds l, posterior biases b
    and expected costs c can be held fixed as s varies. -/
theorem allocation (s : Finset ι) (t : Finset Ω)
    (w : Ω → ℝ) (b l : Ω → ι → ℝ) (c : ι → ℝ) (ε : ℝ)
    (hw : ∀ z ∈ t, 0 ≤ w z) (mass : ∑ z ∈ t, w z = 1)
    (h₀ : ∀ z ∈ t, ∀ i ∈ s, 0 ≤ b z i)
    (h₁ : ∀ z ∈ t, ∀ i ∈ s, b z i ≤ 1)
    (hl : ∀ z ∈ t, ∀ i ∈ s, 0 ≤ l z i)
    (odds : ∀ z ∈ t, ∀ i ∈ s, Real.exp (-l z i) ≤ 1 - b z i)
    (cost : ∀ i ∈ s, ∑ z ∈ t, w z * b z i * l z i ≤ c i)
    (he : ε ≤ 1/3)
    (correct : 1 - 2*ε ≤ ∑ z ∈ t, w z * ∏ i ∈ s, b z i) :
    ∑ i ∈ s, Real.exp (-3 * c i) / 6 ≤ ε := by
  let B (z : Ω) := ∏ i ∈ s, b z i
  change 1 - 2*ε ≤ ∑ z ∈ t, w z * B z at correct
  have bp (z) (hz : z ∈ t) : 0 ≤ B z := prod_nonneg (h₀ z hz)
  have avg : 1/3 ≤ ∑ z ∈ t, w z * B z := by linarith
  have lower (i) (hi : i ∈ s) :
      Real.exp (-3 * c i) / 3 ≤ ∑ z ∈ t, w z * B z * Real.exp (-l z i) := by
    have budget : (∑ z ∈ t, w z * B z * l z i) ≤ c i := by
      refine le_trans (sum_le_sum fun z hz => ?_) (cost i hi)
      exact mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left
        (score_le s (b z) (h₀ z hz) (h₁ z hz) hi) (hw z hz)) (hl z hz i hi)
    have pos : 0 ≤ c i := le_trans (sum_nonneg fun z hz =>
      mul_nonneg (mul_nonneg (hw z hz) (bp z hz)) (hl z hz i hi)) budget
    exact weighted t w B (fun z => l z i) (c i) hw bp pos avg budget
  have upper (z) (hz : z ∈ t) :
      (∑ i ∈ s, w z * B z * Real.exp (-l z i)) ≤ w z * (1 - B z) := by
    rw [← mul_sum, mul_assoc]
    apply mul_le_mul_of_nonneg_left _ (hw z hz)
    exact le_trans (mul_le_mul_of_nonneg_left (sum_le_sum (odds z hz)) (bp z hz))
      (defect s (b z) (h₀ z hz) (h₁ z hz))
  have a := sum_le_sum lower
  rw [sum_comm] at a
  have h := a.trans (sum_le_sum upper)
  simp_rw [mul_sub, mul_one] at h
  rw [sum_sub_distrib, mass] at h
  simp_rw [div_eq_mul_inv, ← sum_mul] at h ⊢
  linarith only [h, correct]

/-- A covered coordinate has a positive cost, absorbing the additive
    constant from changing a posterior bias to a feasible tolerance. -/
theorem floor_cost (t : Finset Ω) (w b l : Ω → ℝ)
    (hw : ∀ z ∈ t, 0 ≤ w z) (mass : ∑ z ∈ t, w z = 1)
    (hb : ∀ z ∈ t, 0 ≤ b z)
    (odds : ∀ z ∈ t, Real.exp (-l z) ≤ 1 - b z)
    (avg : 1/3 ≤ ∑ z ∈ t, w z * b z) :
    1/9 ≤ ∑ z ∈ t, w z * b z * l z := by
  have step (z) (hz : z ∈ t) :
      (2/3) * (w z * b z) - (1/9) * w z ≤ w z * b z * l z := by
    have h : b z ≤ l z := by linarith [odds z hz, Real.add_one_le_exp (-l z)]
    have m := mul_le_mul_of_nonneg_left h (hb z hz)
    have aux : (2/3) * b z - (1/9) ≤ b z * l z := by
      nlinarith only [m, sq_nonneg (b z - 1/3)]
    linarith only [mul_le_mul_of_nonneg_left aux (hw z hz)]
  have total := sum_le_sum step
  rw [sum_sub_distrib, ← mul_sum, ← mul_sum, mass] at total
  linarith only [total, avg]

#print axioms allocation
#print axioms floor_cost
end NoisyReport
