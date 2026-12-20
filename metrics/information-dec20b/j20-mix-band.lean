import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace QuadraticBand

/-- Entropy of a rounded projection is paid for by growth of the squared mean. -/
theorem charge (t h gain : ℝ) (large : 8 ≤ t)
    (code : h ≤ 2+t) (growth : t^2-1/4 ≤ gain) : 4*h ≤ gain := by
  nlinarith [mul_nonneg (sub_nonneg.mpr large) (sub_nonneg.mpr large)]

theorem budget (h d e : ℝ) (leaves : e ≤ 2*(d+h))
    (splits : 4*h ≤ e) : h ≤ d := by linarith

/-- Squared column weights c, mean absolute predictable biases b.
    F,L are Frobenius and operator norms. No ambient dimension in the cost. -/
theorem weightedBias {ι : Type*} (s : Finset ι) (c b : ι → ℝ)
    (F L d : ℝ) (cn : ∀ i ∈ s, 0 ≤ c i) (cc : ∀ i ∈ s, c i ≤ L^2)
    (cf : (∑ i ∈ s, c i) = F^2) (bb : (∑ i ∈ s, (b i)^2) ≤ 2*d) :
    (∑ i ∈ s, c i*b i)^2 ≤ L^2*F^2*(2*d) := by
  have hh : (∑ i ∈ s, (c i)^2) ≤ L^2*F^2 := by
    rw [← cf, Finset.mul_sum]
    apply Finset.sum_le_sum
    intro i hi
    rw [pow_two (c i)]
    exact mul_le_mul_of_nonneg_right (cc i hi) (cn i hi)
  exact (Finset.sum_mul_sq_le_sq_mul_sq s c b).trans
    (mul_le_mul hh bb (Finset.sum_nonneg fun i _ => sq_nonneg (b i))
      (mul_nonneg (sq_nonneg L) (sq_nonneg F)))

/-- The shift is allowed to depend on the second side and the record alone. -/
theorem coupling (x y u v m w : ℝ) :
    x*w*y = m*w*y + u*w*v + (x-m)*w*(y-v) + (x-m-u)*w*v := by ring

#print axioms charge
#print axioms budget
#print axioms weightedBias
#print axioms coupling
end QuadraticBand
