import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Data.Real.Sqrt
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.NormNum

/-! The strict chord bound and the finite moment argument for noisy acquisition.
    Logs are natural. Histories may include all the randomness of both parties. -/

namespace SingletonRate
open Real Finset

private lemma tangent {x a : ℝ} (hx : 0 < x) (ha : 0 < a) :
    log x - log a ≤ x / a - 1 := by
  rw [← log_div hx.ne' ha.ne']
  exact log_le_sub_one_of_pos (div_pos hx ha)

/-- Equation (3). Apply the tangent bound first to the two square roots
    at their weighted mean, then to its square at the mean of the squares. -/
lemma chord (p : ℝ) (hp : 0 ≤ p) (hp' : p ≤ 1) :
    p * (1 - p) / 16 - p * log 2 ≤ log (1 - p / 2) := by
  let r := Real.sqrt (1/2)
  have hr : 0 < r := Real.sqrt_pos.mpr (by norm_num)
  have hr2 : r^2 = 1/2 := Real.sq_sqrt (by norm_num)
  have hu : r ≤ 3/4 := by nlinarith
  have hlog : 2 * log r = -log 2 := by
    have h := Real.log_pow r 2
    rw [hr2, log_div one_ne_zero (by norm_num), log_one] at h
    norm_num at h
    exact h.symm
  let a := 1-p+p*r
  have ha : 0 < a := by
    dsimp [a]
    rcases hp.eq_or_lt with h | h
    · rw [← h]
      norm_num
    exact add_pos_of_nonneg_of_pos (sub_nonneg.mpr hp') (mul_pos h hr)
  have hmean : p * log r ≤ log a := by
    have h := tangent zero_lt_one ha
    rw [log_one] at h
    have h₁ := mul_le_mul_of_nonneg_left h (sub_nonneg.mpr hp')
    have h₂ := mul_le_mul_of_nonneg_left (tangent hr ha) hp
    have hw : (1-p)*(1/a)+p*(r/a) = 1 := by
      rw [← mul_div_assoc, ← mul_div_assoc, ← add_div, mul_one, div_self ha.ne']
    linarith only [hw, h₁, h₂]
  have hz : 0 < 1-p/2 := by linarith
  have h := tangent (pow_pos ha 2) hz
  rw [Real.log_pow, Nat.cast_ofNat] at h
  have gap : p*(1-p)/16 ≤ 1-a^2/(1-p/2) := by
    rw [le_sub_comm, div_le_iff₀ hz]
    have hv := mul_nonneg hp (sub_nonneg.mpr hp')
    have hsq : 1/16 ≤ (1-r)^2 := by nlinarith
    have heq : 1-p/2-a^2 = p*(1-p)*(1-r)^2 := by
      dsimp [a]
      linarith only [congrArg (fun x : ℝ => p*x) hr2]
    linarith only [heq, mul_le_mul_of_nonneg_left hsq hv, mul_nonneg hp hv]
  linarith only [h, hmean, gap, congrArg (fun x : ℝ => p*x) hlog]

variable {ι Ω : Type}

/-- A weighted finite log moment is bounded by the log of any positive
    upper bound on the weighted arithmetic mean. -/
lemma logMoment (t : Finset Ω) (w x : Ω → ℝ) {B : ℝ} (hB : 0 < B)
    (hw : ∀ z ∈ t, 0 ≤ w z) (mass : ∑ z ∈ t, w z = 1)
    (hx : ∀ z ∈ t, 0 < x z) (budget : ∑ z ∈ t, w z * x z ≤ B) :
    ∑ z ∈ t, w z * log (x z) ≤ log B := by
  have h (z) (hz : z ∈ t) :
      w z * log (x z) - w z * log B ≤ w z * x z * B⁻¹ - w z := by
    have h' := mul_le_mul_of_nonneg_left (tangent (hx z hz) hB) (hw z hz)
    rw [div_eq_mul_inv] at h'
    linarith only [h']
  have hs := sum_le_sum h
  rw [sum_sub_distrib, sum_sub_distrib, ← sum_mul, ← sum_mul, mass, one_mul] at hs
  have hbound := mul_le_mul_of_nonneg_right budget (inv_nonneg.mpr hB.le)
  rw [mul_inv_cancel₀ hB.ne'] at hbound
  linarith only [hs, hbound]

/-- Equation (4), with B = 2^q (3/4)^m and D = m/3 supplied by the model.
    p z i may be the error of either reconstruction bit on history z. -/
theorem varianceBudget (s : Finset ι) (t : Finset Ω)
    (w : Ω → ℝ) (p : Ω → ι → ℝ) {B D : ℝ} (hB : 0 < B)
    (hw : ∀ z ∈ t, 0 ≤ w z) (mass : ∑ z ∈ t, w z = 1)
    (h₀ : ∀ z ∈ t, ∀ i ∈ s, 0 ≤ p z i)
    (h₁ : ∀ z ∈ t, ∀ i ∈ s, p z i ≤ 1)
    (moment : ∑ z ∈ t, w z * ∏ i ∈ s, (1 - p z i / 2) ≤ B)
    (loss : ∑ z ∈ t, w z * ∑ i ∈ s, p z i ≤ D) :
    ∑ z ∈ t, w z * ∑ i ∈ s, (p z i * (1 - p z i) / 16) ≤ log B + D * log 2 := by
  let f (z : Ω) (i : ι) := 1 - p z i / 2
  have hf (z) (hz : z ∈ t) (i) (hi : i ∈ s) : 0 < f z i := by
    dsimp [f]
    linarith only [h₁ z hz i hi]
  have h := logMoment t w (fun z => ∏ i ∈ s, f z i) hB hw mass
    (fun z hz => prod_pos (hf z hz)) moment
  have hd := mul_le_mul_of_nonneg_right loss (log_nonneg (show (1:ℝ) ≤ 2 by norm_num))
  rw [sum_mul] at hd
  refine le_trans ?_ (add_le_add h hd)
  rw [← sum_add_distrib]
  refine sum_le_sum fun z hz => ?_
  rw [mul_assoc, ← mul_add, Real.log_prod s (f z) (fun i hi => (hf z hz i hi).ne'),
    sum_mul, ← sum_add_distrib]
  refine mul_le_mul_of_nonneg_left (sum_le_sum fun i hi => ?_) (hw z hz)
  exact sub_le_iff_le_add.mp (chord (p z i) (h₀ z hz i hi) (h₁ z hz i hi))

#print axioms chord
#print axioms varianceBudget

end SingletonRate
