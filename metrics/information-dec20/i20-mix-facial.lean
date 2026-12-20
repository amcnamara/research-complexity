import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open Finset
namespace FacialCap

/-- The edge attenuation, including a site left unchanged. -/
theorem attenuation (a b t : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b)
    (atop : a ≤ t) (btop : b ≤ t) (ht : t ≤ 1) :
    |(1-a)*(1-b) - 1| ≤ 2*t := by
  rw [abs_le]
  constructor
  · nlinarith [mul_nonneg ha hb]
  · nlinarith [mul_nonneg ha (sub_nonneg.mpr (btop.trans ht))]

/-- The loss on arbitrary signed edges is charged to a sum of
absolute centered scores. -/
theorem loss {ι : Type} (s : Finset ι) (a b c : ι → ℝ) (t : ℝ)
    (upper : t ≤ 1)
    (l : ∀ i ∈ s, 0 ≤ a i ∧ a i ≤ t)
    (r : ∀ i ∈ s, 0 ≤ b i ∧ b i ≤ t) :
    |∑ i ∈ s, ((1-a i)*(1-b i) - 1) * c i| ≤ 2*t * ∑ i ∈ s, |c i| := by
  refine (abs_sum_le_sum_abs _ _).trans ?_
  rw [mul_sum]
  apply sum_le_sum
  intro i hi
  rw [abs_mul]
  exact mul_le_mul_of_nonneg_right
    (attenuation _ _ _ (l i hi).1 (r i hi).1 (l i hi).2 (r i hi).2 upper)
    (abs_nonneg _)

/-- Exact mean-preserving joint insertion under arbitrary linear fields,
including those that vanish on both equal sign states. -/
theorem equality (p t a b : ℝ) :
    (p-t/2)*(a+b) + (1-p-t/2)*(-a-b) + (t/2)*(a-b) + (t/2)*(-a+b)
      = p*(a+b) + (1-p)*(-a-b) := by ring

#print axioms attenuation
#print axioms loss
#print axioms equality
end FacialCap
