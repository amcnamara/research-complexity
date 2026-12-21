import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace SpinPanel
open Finset

theorem floor (h v j d : ℝ) (hv : v ≤ 1/4) (hj : -1/16 ≤ j)
    (hd : d ≤ 1/16) :
    1/4 ≤ 1+h+(h^2-v)/2+j-d := by
  nlinarith [sq_nonneg (h+1)]

/-- Contraction after splitting a symmetric difference into disjoint pieces. -/
theorem contraction {ι κ : Type} (s : Finset ι) (t : Finset κ)
    (f : ι → κ → ℝ) :
    (∑ i ∈ s, ∑ j ∈ s, (∑ k ∈ t, f i k * f j k)^2)
    ≤ (∑ i ∈ s, ∑ k ∈ t, (f i k)^2)^2 := by
  calc
    _ ≤ ∑ i ∈ s, ∑ j ∈ s,
        (∑ k ∈ t, (f i k)^2)*(∑ k ∈ t, (f j k)^2) := by
        exact sum_le_sum fun i _ => sum_le_sum fun j _ =>
          sum_mul_sq_le_sq_mul_sq t (f i) (f j)
    _ = _ := by simp only [← mul_sum, ← sum_mul, sq]

theorem cubicLog (r s v : ℝ) :
    -(r^3+3*r*s)/6+v*r/2 = -r^3/6+r*(v-s)/2 := by ring

theorem fourthLog (r s v : ℝ) :
    (r^4+6*r^2*s+3*s^2)/8 - v*(r^2+s)/4 - v^2/8 =
    (r^4+6*r^2*s-2*v*r^2+(s-v)*(3*s+v))/8 := by ring

theorem tiltBudget (m2 tr2 mixed t v w : ℝ)
    (hm : m2 = t*v) (ha : tr2 = 2*t*w) (hc : mixed = 0) :
    m2+(mixed+tr2)/2-t*(v+w)/2 - (m2/2+tr2/4) = 0 := by
  rw [hm, ha, hc]
  ring

#print axioms floor
#print axioms contraction
#print axioms cubicLog
#print axioms fourthLog
#print axioms tiltBudget
end SpinPanel
