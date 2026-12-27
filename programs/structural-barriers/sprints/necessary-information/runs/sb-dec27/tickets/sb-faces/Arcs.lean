import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

/-! Lower bounds after pairing the deficits of arc incidences. -/
namespace FaceArcs
open Finset

theorem pairs {I : Type} [Fintype I] (q d : I → ℚ) (m E : ℚ)
    (nn : ∀ i, 0 ≤ q i) (total : ∑ i, q i = E)
    (mp : ∀ i, m ≤ d i) : E*m ≤ ∑ i, q i*d i := by
  rw [← total, sum_mul]
  exact sum_le_sum (fun i _ => mul_le_mul_of_nonneg_left (mp i) (nn i))

/-- S is the sum of individual demands, m the least paired demand,
b the baseline mass per start, E the total surplus and t the weight of
non-arc types. No positivity of b - t is needed. -/
theorem mixed {b E t S m arcs other : ℚ}
    (pos : 0 ≤ t) (ub : t ≤ E)
    (first : (b-t)*S + (E+11*t)*m ≤ arcs)
    (second : 4*t - E ≤ other) :
    b*S + E*m - E*(1 + max 0 (S-11*m-4)) ≤ arcs + other := by
  rcases le_total 0 (S-11*m-4) with h | h
  · rw [max_eq_right h]
    linarith [mul_le_mul_of_nonneg_right ub h]
  · rw [max_eq_left h]
    linarith [mul_nonpos_of_nonneg_of_nonpos pos h]

#print axioms pairs
#print axioms mixed
end FaceArcs
