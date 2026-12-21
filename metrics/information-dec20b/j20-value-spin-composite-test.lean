import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace CompositeSpin
open Finset

/-- On the enforced progression the quadratic penalty has the two desired minima. -/
theorem progression (r p a k : ℤ) (h : r = -a + 2*p*k) :
    0 ≤ (r+a)*(r+a-2*p) ∧
      ((r+a)*(r+a-2*p) = 0 ↔ r = -a ∨ r = 2*p-a) := by
  constructor
  · have he : (r+a)*(r+a-2*p) = (2*p)^2*(k*(k-1)) := by rw [h]; ring
    rw [he]
    apply mul_nonneg (sq_nonneg _)
    rcases le_or_gt k 0 with hk | hk
    · exact mul_nonneg_of_nonpos_of_nonpos hk (by linarith)
    · exact mul_nonneg hk.le (Int.sub_nonneg_of_le (Int.add_one_le_of_lt hk))
  · rw [mul_eq_zero]
    constructor
    · rintro (hh | hh)
      · left; linarith
      · right; linarith
    · rintro (hh | hh)
      · left; linarith
      · right; linarith

theorem traceCoefficient (u r q : ℝ) :
    u^2/36 * (6*r^3+9*(-2*q)*r) = u^2/6*(r^3-3*q*r) := by ring

theorem quarticCancellation (u q : ℝ) :
    u^2/576 * (9*12*q^2+72*(-2*q)*q+24*3*q^2) -
      (u*(-2*q)/8)^2 = 0 := by ring

theorem normalizer (c b : ℝ) :
    c^2/4 + (c^2*b^4/12)/2 = c^2*(1/2+b^4/12)/2 := by ring

/-- One-sided domination on good records suffices. The slack term may absorb
    the difference between the limiting score approximation and the target. -/
theorem positivePart {ι : Type} (s : Finset ι) (B Q bad slack : ι → ℝ)
    (c : ℝ) (hc : 1 ≤ c)
    (hq : ∀ i ∈ s, 0 ≤ Q i) (hn : ∑ i ∈ s, Q i = 1)
    (hb : ∀ i ∈ s, 0 ≤ bad i + slack i)
    (hu : ∀ i ∈ s, B i ≤ c*Q i + bad i + slack i) :
    ∑ i ∈ s, max (B i - Q i) 0 ≤
      c - 1 + ∑ i ∈ s, (bad i + slack i) := by
  calc
    _ ≤ ∑ i ∈ s, ((c-1)*Q i + (bad i+slack i)) := by
      refine sum_le_sum fun i hi => max_le ?_ ?_
      · linarith [hu i hi]
      · exact add_nonneg (mul_nonneg (sub_nonneg.mpr hc) (hq i hi)) (hb i hi)
    _ = _ := by rw [sum_add_distrib, ← mul_sum, hn, mul_one]

#print axioms progression
#print axioms traceCoefficient
#print axioms quarticCancellation
#print axioms normalizer
#print axioms positivePart
end CompositeSpin
