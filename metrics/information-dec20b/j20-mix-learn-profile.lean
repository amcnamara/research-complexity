import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace LearnProfile
open Finset

/-- Fixed transcript: the learner may randomize and output any law.
The hit sets around different parameters are disjoint. -/
theorem hit_budget {ι α : Type*} (s : Finset ι) (w : Finset α)
    (like : ι → α → ℝ) (hit : ι → α → ℝ) (ref : α → ℝ) (cap : ℝ)
    (bound : ∀ i ∈ s, ∀ x ∈ w, like i x ≤ cap * ref x)
    (hn : ∀ i ∈ s, ∀ x ∈ w, 0 ≤ hit i x)
    (nonneg : ∀ x ∈ w, 0 ≤ cap * ref x)
    (disjoint : ∀ x ∈ w, ∑ i ∈ s, hit i x ≤ 1)
    (one : ∑ x ∈ w, ref x = 1) :
    (∑ i ∈ s, ∑ x ∈ w, like i x * hit i x) ≤ cap := by
  rw [sum_comm]
  calc
    _ ≤ ∑ x ∈ w, cap * ref x := by
      refine sum_le_sum ?_
      intro x hx
      calc
        _ ≤ ∑ i ∈ s, (cap * ref x) * hit i x :=
          sum_le_sum fun i hi => mul_le_mul_of_nonneg_right
            (bound i hi x hx) (hn i hi x hx)
        _ ≤ _ := by
          rw [← mul_sum]
          exact mul_le_of_le_one_right (nonneg x hx) (disjoint x hx)
    _ = _ := by rw [← mul_sum, one, mul_one]

/-- Tilt the first of two standard normal scores of correlation t. -/
theorem sum_diff (t : ℝ) :
    (1/2 + (1-t^2/2) + t = (1+t)*(3-t)/2) ∧
    (1/2 + (1-t^2/2) - t = (1-t)*(3+t)/2) ∧
    (1-t^2/2 - 1/2 = (1-t^2)/2) := by
  constructor
  · ring
  constructor <;> ring

theorem ratio (t : ℝ) :
    ((1-t^2)/2)^2 * (9-t^2) =
    (1-t^2)*(((1+t)*(3-t)/2)*((1-t)*(3+t)/2)) := by ring

/-- If T has second moment one and fourth moment ≤ 9, two
Cauchy inequalities force its absolute first moment ≥ 1/3. -/
theorem abs_floor (m1 m3 : ℝ) (h0 : 0 ≤ m1)
    (h13 : 1 ≤ m1*m3) (h33 : m3^2 ≤ 9) :
    1/3 ≤ m1 := by
  have h : m3 ≤ 3 := by nlinarith
  nlinarith [mul_le_mul_of_nonneg_left h h0]

theorem local_gap (e d h : ℝ) (ep : 0 < e)
    (scale : 28*e ≤ h) (sep : h ≤ d) : 2*e < d/12 := by linarith

#print axioms hit_budget
#print axioms sum_diff
#print axioms ratio
#print axioms abs_floor
#print axioms local_gap
end LearnProfile
