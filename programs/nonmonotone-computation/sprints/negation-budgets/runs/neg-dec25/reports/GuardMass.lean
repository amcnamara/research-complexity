import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace GuardMass
open Finset

/-- Signed columns, possibly overlapping. Each error is measured between
    coupled and independent evaluation of the same column. -/
theorem estimate {ι : Type*} (s : Finset ι) (a d : ι → ℝ)
    {η W : ℝ} (nonneg : 0 ≤ η)
    (bias : ∀ i ∈ s, |d i| ≤ η) (mass : ∑ i ∈ s, |a i| ≤ W) :
    |∑ i ∈ s, a i * d i| ≤ W * η := by
  calc
    _ ≤ ∑ i ∈ s, |a i * d i| := abs_sum_le_sum_abs _ _
    _ ≤ ∑ i ∈ s, |a i| * η := by
      refine sum_le_sum fun i hi => ?_
      rw [abs_mul]
      exact mul_le_mul_of_nonneg_left (bias i hi) (abs_nonneg _)
    _ ≤ W * η := by
      rw [← sum_mul]
      exact mul_le_mul_of_nonneg_right mass nonneg

/-- Two errors from approximating the guard, one coupling error,
    and one error replacing the key order by the layer law. -/
theorem spread {x u v y z γ : ℝ}
    (h : |x-u| ≤ γ/16) (k : |u-v| ≤ γ/16)
    (l : |v-y| ≤ γ/16) (m : |y-z| ≤ γ/16) :
    |x-z| ≤ γ/4 := by
  rw [abs_le] at *
  constructor <;> linarith

/-- If a fraction θ of draws is expensive, grant these draws all levels.
    Cheap draws get one level plus the exceptions and intersection charges. -/
theorem frequency {a p θ e t : ℝ}
    (ha : 1 < a) (cheap : t ≤ 1 - θ + e)
    (all : a * p ≤ a * θ + t) :
    (a * p - 1 - e) / (a - 1) ≤ θ := by
  rw [div_le_iff₀ (by linarith : 0 < a - 1)]
  linarith

#print axioms estimate
#print axioms spread
#print axioms frequency
end GuardMass
