import Mathlib.MeasureTheory.Measure.Haar.NormedSpace

namespace QuarticTreeSampler
open Finset

/-- Total binary symbols used by trees at orders 1 through N+1, before
    factoring in the fractional precision. -/
theorem slots (n N : ℕ) :
    ∑ i ∈ range (N+1), ((i-1) + i + n*(2*i+1)) =
      N^2 + n*(N+1)^2 := by
  induction N with
  | zero => simp
  | succ N ih =>
    rw [sum_range_succ, ih, Nat.succ_sub_one]
    ring

/-- A fixed directional component of a centered tree error.
    The drift and past are held fixed. -/
theorem centered {α : Type*} (s : Finset α) (w f : α → ℝ) (a h : ℝ)
    (hw : ∑ i ∈ s, w i = 1) (hf : ∑ i ∈ s, w i * f i = 0) :
    ∑ i ∈ s, w i * (a - h * f i)^2 =
      a^2 + h^2 * ∑ i ∈ s, w i * (f i)^2 := by
  have he : ∀ i, w i * (a-h*f i)^2 =
      a^2*w i - (2*a*h)*(w i*f i) + h^2*(w i*f i^2) := by
    intro i
    ring
  simp_rw [he]
  rw [sum_add_distrib, sum_sub_distrib, ← mul_sum, ← mul_sum, ← mul_sum, hw, hf]
  ring

/-- Slack used at a uniform RMS barrier in (6). -/
theorem slack (h : ℝ) (h0 : 0 ≤ h) (h1 : h ≤ 1) :
    (1-h/2)^2 + h/16 ≤ (1-h/4)^2 := by
  nlinarith [mul_nonneg h0 (sub_nonneg.mpr h1)]

/-- Convert the square-root inequality to induction, keeping the
    additive bias and finite-grid errors separate from the variance. -/
theorem barrier (h D d y v err : ℝ) (h0 : 0 ≤ h) (h1 : h ≤ 1)
    (hd : 0 ≤ d) (hdD : d ≤ D) (hv : v ≤ h*D^2/16)
    (he : err ≤ h*D/4)
    (step : y ≤ Real.sqrt ((1-h/2)^2 * d^2 + v) + err) : y ≤ D := by
  have hD : 0 ≤ D := hd.trans hdD
  have hsq : (1-h/2)^2 * d^2 + v ≤ ((1-h/4)*D)^2 := by
    calc
      _ ≤ (1-h/2)^2 * D^2 + h*D^2/16 :=
        add_le_add (mul_le_mul_of_nonneg_left
          (pow_le_pow_left₀ hd hdD 2) (sq_nonneg _)) hv
      _ = ((1-h/2)^2 + h/16)*D^2 := by ring
      _ ≤ (1-h/4)^2*D^2 :=
        mul_le_mul_of_nonneg_right (slack h h0 h1) (sq_nonneg D)
      _ = _ := by ring
  have hz := Real.sqrt_le_iff.mpr
    (And.intro (mul_nonneg (by linarith : 0 ≤ 1-h/4) hD) hsq)
  linarith

#print axioms slots
#print axioms centered
#print axioms slack
#print axioms barrier
end QuarticTreeSampler
