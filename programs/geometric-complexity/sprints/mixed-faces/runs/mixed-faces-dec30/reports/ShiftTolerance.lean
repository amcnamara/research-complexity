import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ShiftTolerance
open Finset

/-- Combined mass lost by removing the low fibers on either side. -/
theorem truncate (loss x y a k paid : ℝ)
    (cover : loss ≤ x + y) (capacity : x + y ≤ 2 * a * k)
    (half : a * k ≤ 2 * paid) : loss ≤ 4 * paid := by
  linarith only [cover, capacity, half]

/-- Apply the threshold estimate slot by slot before summing norms. -/
theorem budget {I : Type*} (s : Finset I) (mass weight paid : I → ℝ)
    (hw : ∀ i ∈ s, 0 ≤ weight i) (h : ∀ i ∈ s, mass i ≤ 4 * paid i)
    (p m : ℝ) (hp : 0 ≤ p) (hm : 0 ≤ m)
    (estimate : 2048 * ∑ i ∈ s, weight i * paid i ≤ 7*p*m) :
    64 * ∑ i ∈ s, weight i * mass i ≤ p*m := by
  have aux : ∑ i ∈ s, weight i * mass i ≤ 4 * ∑ i ∈ s, weight i * paid i := by
    rw [mul_sum]
    refine sum_le_sum fun i hi => ?_
    have bound := mul_le_mul_of_nonneg_left (h i hi) (hw i hi)
    linarith only [bound]
  linarith only [aux, estimate, mul_nonneg hp hm]

/-- For a failed label, more than half the pairs have norm error above m/8. -/
theorem labels (bad p m : ℝ) (hm : 0 < m)
    (lower : bad * (m/16) ≤ p*m/64) : 4*bad ≤ p := by
  apply le_of_mul_le_mul_right _ hm
  linarith

/-- Compare the two logarithmic estimates on successful sampling. -/
theorem spread (m r S probLog lnTwo : ℝ) (hm : 128 ≤ m)
    (hr : r ≤ 2*m+2) (hl : lnTwo ≤ 1)
    (lo : -lnTwo - 2*S ≤ probLog)
    (hi : 2*m*probLog ≤ -3*m^2/16 + r + 2*m*S) : 48*S ≥ m := by
  have h : 0 < m := by linarith
  have hlo := mul_le_mul_of_nonneg_left lo (show 0 ≤ 2*m by linarith)
  have hlm := mul_le_mul_of_nonneg_left hl h.le
  apply le_of_mul_le_mul_right _ h
  nlinarith only [hlo, hi, hr, hlm, hm, mul_nonneg (sub_nonneg.mpr hm) h.le]

/-- Normalize the tail bound after averaging over physical slots. -/
theorem average (p a b total : ℝ) (hb : 0 < b)
    (mass : 64*total ≥ p*a) :
    1024*b*(total/(16*b)) ≥ p*a := by
  have eq : 1024*b*(total/(16*b)) = 64*total := by
    rw [show 1024*b = 64*(16*b) by ring, mul_assoc,
      mul_div_cancel₀ _ (ne_of_gt (show 0 < 16*b by linarith))]
  linarith

#print axioms truncate
#print axioms budget
#print axioms labels
#print axioms spread
#print axioms average
end ShiftTolerance
