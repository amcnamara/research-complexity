import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/-! Comparison under the law weighted by the smallest receiver's success
fraction. Real.log 0 = 0 is harmless since that weight then vanishes. -/
namespace Counts
open Real

noncomputable def loss (x : ℝ) := x * log x - (x - 1)

lemma basic {x : ℝ} (hx : 0 ≤ x) : 0 ≤ loss x := by
  rcases hx.eq_or_lt with h|h
  · rw [← h]
    norm_num [loss]
  have t := mul_le_mul_of_nonneg_left (one_sub_inv_le_log_of_pos h) hx
  rw [mul_sub, mul_inv_cancel₀ h.ne', mul_one] at t
  exact sub_nonneg.mpr t

lemma double (x : ℝ) : loss (x ^ 2) = (x - 1)^2 + 2*x*loss x := by
  unfold loss
  rw [Real.log_pow]
  push_cast
  ring

lemma fourth {x : ℝ} (hx : 0 ≤ x) (cap : x ≤ 4) :
    (x-1)^2 ≤ 9*loss x := by
  let r := √x
  have hr : 0 ≤ r := sqrt_nonneg _
  have e : r^2 = x := sq_sqrt hx
  have a : (r+1)^2 ≤ 9 := by nlinarith
  rw [← e, double]
  have p := mul_le_mul_of_nonneg_left a (sq_nonneg (r-1))
  nlinarith only [p, mul_nonneg hr (basic hr)]

lemma second {x : ℝ} (hx : 0 ≤ x) (cap : x ≤ 2) :
    (x-1)^2 ≤ 5*loss x := by
  let r := √x
  have hr : 0 ≤ r := sqrt_nonneg _
  have e : r^2 = x := sq_sqrt hx
  have b : r ≤ 3/2 := by nlinarith
  have a : (r+1)^2 ≤ 5*(1+2*r/9) := by nlinarith
  rw [← e, double]
  have p := mul_le_mul_of_nonneg_left a (sq_nonneg (r-1))
  have q := mul_le_mul_of_nonneg_left (fourth hr (by linarith)) hr
  nlinarith only [p, q]

theorem tilt {x y d : ℝ} (hx : 0 ≤ x) (hy : 0 ≤ y) (cap : y ≤ 2)
    (le : x ≤ d*y) (hd : 0 ≤ d) :
    x*(y-1) - (4/5)*d*(y-1)^2 ≤ x*log y := by
  rcases hy.eq_or_lt with h|h
  · rw [← h] at le ⊢
    simp only [mul_zero] at le
    rw [le_antisymm le hx]
    nlinarith
  have p := mul_le_mul_of_nonneg_right le (sub_nonneg.mpr (log_le_sub_one_of_pos h))
  have q := mul_le_mul_of_nonneg_left (second hy cap) hd
  unfold loss at q
  nlinarith only [p, q]

variable {I W : Type*}

theorem product (s : Finset I) (f : I → ℝ) {x : ℝ} (hx : 0 ≤ x)
    (pos : 0 < x → ∀ i ∈ s, 0 < f i) :
    x + ∑ i ∈ s, x*log (f i) ≤ x*(∏ i ∈ s, f i) := by
  rcases hx.eq_or_lt with h|h
  · simp [← h]
  have good := pos h
  have hprod := Finset.prod_pos good
  rw [← Finset.mul_sum, ← Real.log_prod _ _ (fun i hi => (good i hi).ne')]
  have m := mul_le_mul_of_nonneg_left (log_le_sub_one_of_pos hprod) hx
  linarith

/-- Finite sums avoid any choice of normalization. The gain associated
with each additional receiver needs only a two-variable estimate. -/
theorem aggregate (Ω : Finset W) (s : Finset I) (x : W → ℝ) (y : W → I → ℝ)
    (gain : I → ℝ) (hx : ∀ w ∈ Ω, 0 ≤ x w)
    (pos : ∀ w ∈ Ω, 0 < x w → ∀ i ∈ s, 0 < y w i)
    (lower : ∀ i ∈ s, gain i ≤ ∑ w ∈ Ω, x w * log (y w i)) :
    (∑ w ∈ Ω, x w) + ∑ i ∈ s, gain i ≤ ∑ w ∈ Ω, x w * ∏ i ∈ s, y w i := by
  refine le_trans (add_le_add le_rfl (Finset.sum_le_sum lower)) ?_
  rw [Finset.sum_comm, ← Finset.sum_add_distrib]
  exact Finset.sum_le_sum (fun w hw => product s (y w) (hx w hw) (pos w hw))

#print axioms fourth
#print axioms tilt
#print axioms aggregate
end Counts
