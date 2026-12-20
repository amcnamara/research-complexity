import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

noncomputable section
namespace ValueFeedback
open Finset

/-- Bob retaining a guessed-feedback sublaw preserves the same fraction
of every row's overlap. Inputs are arbitrary finite nonnegative measures. -/
theorem guessed {Z : Type} [Fintype Z] (target actual simulated : Z → ℝ)
    (a : ℝ) (ha : 0 ≤ a) (hb : a ≤ 1) (ht : ∀ z, 0 ≤ target z)
    (dom : ∀ z, a * actual z ≤ simulated z) :
    a * (∑ z, min (target z) (actual z)) ≤
       ∑ z, min (target z) (simulated z) := by
  rw [mul_sum]
  refine sum_le_sum fun z _ => le_min ?_ ?_
  · exact (mul_le_mul_of_nonneg_left (min_le_left _ _) ha).trans
      (mul_le_of_le_one_left (ht z) hb)
  · exact (mul_le_mul_of_nonneg_left (min_le_right _ _) ha).trans (dom z)

/-- For uniform ternary inputs the response rows at a blank have sum m
after common scaling. A uniform posterior on each allowed pair means
the two off-diagonal entries in that column agree. Rows 0 and 1 cannot
then be identical, as would be required if tag 2 shared this feedback. -/
theorem separated (p01 p02 p10 p12 p20 p21 m : ℝ) (pos : 0 < m)
    (r0 : p01 + p02 = m) (r1 : p10 + p12 = m) (r2 : p20 + p21 = m)
    (c0 : p10 = p20) (c1 : p01 = p21) (c2 : p02 = p12) :
    p10 = m / 2 ∧ p01 = m / 2 ∧ p10 ≠ 0 := by
  constructor
  · linarith
  constructor
  · linarith
  intro hz
  linarith

#print axioms guessed
#print axioms separated
end ValueFeedback
