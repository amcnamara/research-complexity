import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open Finset
namespace SerialBroadcast

/-- At a fixed history, z is one entry of the previous cumulative error.
The conditional next distribution and its mean may depend on that history. -/
theorem increment {ι : Type*} (s : Finset ι) (w x : ι → ℝ) (z μ : ℝ)
    (hw : ∀ i ∈ s, 0 ≤ w i) (hx : ∀ i ∈ s, x i ^ 2 ≤ 1)
    (one : ∑ i ∈ s, w i = 1) (mean : ∑ i ∈ s, w i * x i = μ) :
    ∑ i ∈ s, w i * (z + (x i - μ)) ^ 2 ≤ z^2 + 1 := by
  calc
    _ = ∑ i ∈ s, (w i * (z-μ)^2 + 2*(z-μ)*(w i*x i) + w i*x i^2) := by
      refine sum_congr rfl ?_
      intro i _
      ring
    _ ≤ ∑ i ∈ s, (w i * (z-μ)^2 + 2*(z-μ)*(w i*x i) + w i) := by
      refine sum_le_sum ?_
      intro i hi
      have h := mul_le_mul_of_nonneg_left (hx i hi) (hw i hi)
      rw [mul_one] at h
      exact add_le_add_left h _
    _ ≤ z^2 + 1 := by
      rw [sum_add_distrib, sum_add_distrib, ← sum_mul, ← mul_sum, one, mean]
      nlinarith [sq_nonneg μ]

/-- A contraction against the selected direction is paid after summation. -/
theorem selected (obs pred design err : ℝ) (hobs : obs ≤ pred + err)
    (hpred : pred ≤ 2 * design) (hdesign : design ≤ 1) :
    4 * obs ≤ 8 + 4 * err := by linarith

/-- Risk times score second moment dominates the squared signal. -/
theorem risk (q err moment : ℝ) (he : 0 ≤ err)
    (hm : moment ≤ 22) (hcs : q / 4 ≤ err * moment) : q / 88 ≤ err := by
  linarith [mul_le_mul_of_nonneg_left hm he]

#print axioms increment
#print axioms selected
#print axioms risk
end SerialBroadcast
