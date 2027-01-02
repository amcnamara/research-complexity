import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! A payment proof for a single signed array. -/
namespace CurvaturePayment
open Finset

/-- The heavy label test follows from the first two moments of the hit count. -/
theorem heavy {mass hits pairs : ℝ} (pos : 0 < mass) (floor : 3*mass ≤ hits)
    (moment : hits^2 ≤ mass*(hits + 2*pairs)) : hits ≤ pairs := by
  apply le_of_mul_le_mul_left _ pos
  have h : 0 ≤ hits * (hits - 3*mass) := mul_nonneg (by linarith) (by linarith)
  nlinarith

/-- All subsequent comparisons may be made on reduced cuts. -/
theorem delete {score smaller hits pairs across : ℝ}
    (loss : score = smaller + pairs - hits + across)
    (internal : hits ≤ pairs) (cross : 0 ≤ across) : smaller ≤ score := by
  linarith

/-- A shared outside record and the exact slack both have explanations
    on each cut. They do not require a joint choice of hidden masks. -/
theorem retain {I : Type*} [Fintype I] (fee : I → ℝ) (J : Finset I)
    (original : ℝ) (paid : original = ∑ i, fee i)
    (ok : ∀ i, 0 ≤ fee i) :
    0 ≤ ∑ i ∈ J, fee i ∧ ∑ i ∈ J, fee i ≤ original := by
  constructor
  · exact sum_nonneg (fun i _ => ok i)
  · rw [paid]
    exact sum_le_sum_of_subset_of_nonneg (subset_univ _) (fun i _ _ => ok i)

/-- The correction for an arbitrary signed four-edge change
    is determined on split choices, even with unchanged incidences. -/
theorem swap (a b f h : ℝ) :
    a*b + f*h - a*h - b*f = (a-f)*(b-h) := by ring

/-- Represent one symmetric completion as a payment indexed by
    its nonfiller pattern. The last term uses unordered pairs. -/
theorem fill (u v : ℝ) :
    (u+v-1)*(u+v-2)/2 =
    (u-1)*(u-2)/2 + (u-1)*v + v*(v-1)/2 := by ring

#print axioms heavy
#print axioms delete
#print axioms retain
#print axioms swap
#print axioms fill
end CurvaturePayment
