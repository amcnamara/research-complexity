import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace SlackCapacity

/-- Averaging the information cap under the perturbed prior. -/
theorem dilute (cost alt mix cap t : ℝ) (ha : 0 ≤ alt) (ht : 0 ≤ t)
    (hc : (1-t)*cost+t*alt ≤ mix) (limit : mix ≤ cap) :
    (1-t)*cost ≤ cap := by
  linarith [mul_nonneg ht ha]

/-- Missing mass of a product of two truncated rows, averaged over
    shared branch. Only marginal losses need to be controlled. -/
theorem truncate {ι : Type} [Fintype ι]
    (w p q : ι → ℝ) (t : ℝ) (hw : ∀ i, 0 ≤ w i)
    (hp : ∀ i, p i ≤ 1) (hq : ∀ i, q i ≤ 1)
    (left : ∑ i, w i*(1-p i) ≤ t)
    (right : ∑ i, w i*(1-q i) ≤ t) :
    ∑ i, w i*(1-p i*q i) ≤ 2*t := by
  calc
    _ ≤ ∑ i, (w i*(1-p i) + w i*(1-q i)) := by
      apply Finset.sum_le_sum
      intro i _
      rw [← mul_add]
      apply mul_le_mul_of_nonneg_left _ (hw i)
      nlinarith [mul_nonneg (sub_nonneg.mpr (hp i)) (sub_nonneg.mpr (hq i))]
    _ ≤ 2*t := by rw [Finset.sum_add_distrib]; linarith

theorem sample (target clipped sampled actual e t : ℝ)
    (paid : target-sampled ≤ e+4*t)
    (lower : clipped ≤ actual)
    (maximal : sampled ≤ clipped+t+2*t) :
    target-actual ≤ e+7*t := by linarith

#print axioms dilute
#print axioms truncate
#print axioms sample
end SlackCapacity
