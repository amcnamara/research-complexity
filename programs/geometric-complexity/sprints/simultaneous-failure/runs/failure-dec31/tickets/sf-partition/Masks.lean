import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace PartitionMasks
open Finset

/-- Compare the support at the best projected endpoint with the target
translated by the mean negative point. All quantities are scalar readings
in one unit direction. -/
theorem commonTranslate {scale gap high mean bound top center target : ℝ}
    (scalePos : 0 ≤ scale) (growth : 3*bound < scale*gap)
    (spread : gap ≤ high - mean)
    (anchor : scale*high - bound ≤ top)
    (average : center ≤ scale*mean + bound)
    (price : target ≤ bound) :
    target + center < top := by
  have h := mul_le_mul_of_nonneg_left spread scalePos
  linarith

/-- With D or more untouched strict interval factors, fixing all others
leaves the full-dimensional variation used in the independent case. -/
theorem untouched {M D hit tied : ℕ} (size : 4*D ≤ M)
    (mask : 2*hit ≤ M) (few : tied < D) :
    D ≤ M - hit - tied := by omega

/-- Count a separating set only by its actual physical rows. The family
and the fractional weights may be chosen after all witnesses. -/
theorem packing {I G : Type*} [Fintype I] [Fintype G]
    (used : G → I → ℝ) (charge : G → ℝ) (k : ℝ)
    (nonneg : ∀ g, 0 ≤ charge g)
    (large : ∀ g, k ≤ ∑ i, used g i)
    (budget : ∀ i, ∑ g, charge g * used g i ≤ 1) :
    k * ∑ g, charge g ≤ (Fintype.card I : ℝ) := by
  calc
    _ = ∑ g, charge g * k := by rw [mul_comm, sum_mul]
    _ ≤ ∑ g, charge g * ∑ i, used g i := by
      exact sum_le_sum fun g _ => mul_le_mul_of_nonneg_left (large g) (nonneg g)
    _ = ∑ i, ∑ g, charge g * used g i := by
      simp_rw [mul_sum]
      exact sum_comm
    _ ≤ ∑ _i : I, (1 : ℝ) := sum_le_sum fun i _ => budget i
    _ = _ := by simp

/-- If the hull contains the extrapolated target, assign a share tau
to that point and the rest to the mean. -/
theorem centerIdentity (average shift change tau : ℝ)
    (goal : tau * change = shift) :
    (1-tau)*average+tau*(average+change) = average + shift := by
  rw [← goal]
  ring

theorem slackBand {s u tau eps count : ℝ} (t : 0 ≤ tau) (et : tau ≤ eps)
    (pay : tau * count ≤ eps) (h : 0 ≤ s) (hu : 0 ≤ u) (ub : u ≤ count*s) :
    (1-eps)*s ≤ (1-tau)*s + tau*u ∧ (1-tau)*s + tau*u ≤ (1+eps)*s := by
  constructor
  · linarith [mul_le_mul_of_nonneg_right et h, mul_nonneg t hu]
  · linarith [mul_le_mul_of_nonneg_left ub t,
        mul_le_mul_of_nonneg_right pay h, mul_nonneg t h]

#print axioms centerIdentity
#print axioms slackBand
#print axioms commonTranslate
#print axioms untouched
#print axioms packing
end PartitionMasks
