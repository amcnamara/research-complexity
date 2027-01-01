import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open scoped BigOperators

namespace GapFaces

/-- A convex combination inside a positive cell.
    H is the target support and Z is the score of the fixed barycenter.
    No bound on Q is needed. Drop zero weights before applying. -/
theorem vertexLoss {I : Type*} (s : Finset I) (a R Q H Z : I → ℝ)
    {r q h δ : ℝ} (pos : ∀ i ∈ s, 0 < a i) (unit : ∑ i ∈ s, a i = 1)
    (linear : ∑ i ∈ s, a i * R i = r)
    (convex : q ≤ ∑ i ∈ s, a i * Q i)
    (anchor : ∑ i ∈ s, a i * Z i = h)
    (upper : r - q - h ≤ δ)
    (lower : ∀ i ∈ s, H i ≤ R i - Q i + δ) :
    ∃ i ∈ s, H i - Z i ≤ 2 * δ := by
  by_contra! fail
  have ne : s.Nonempty := by
    by_contra emp
    rw [Finset.not_nonempty_iff_eq_empty.mp emp, Finset.sum_empty] at unit
    exact zero_ne_one unit
  have bad : ∑ i ∈ s, a i * (2 * δ) <
      ∑ i ∈ s, a i * (R i - Q i + δ - Z i) := by
    apply Finset.sum_lt_sum_of_nonempty ne
    intro i hi
    exact mul_lt_mul_of_pos_left (by linarith only [fail i hi, lower i hi]) (pos i hi)
  simp only [mul_sub, mul_add, Finset.sum_sub_distrib, Finset.sum_add_distrib,
    ← Finset.sum_mul, unit, one_mul, linear, anchor] at bad
  linarith only [bad, convex, upper]

/-- Adjacent slacks on a prefix chain detect the change of one price. -/
theorem stepLoss {r s B x y : ℝ} (r0 : 0 ≤ r) (rB : r ≤ B)
    (s0 : 0 ≤ s) (sB : s ≤ B) (step : r - s = x - y) :
    |x - y| ≤ B := by
  rw [abs_le]
  constructor <;> linarith

/-- Two sets of the same size. The linear terms cancel by inclusion-exclusion.
    The union and intersection are valid competitors even at a multiple tie. -/
theorem collision {a b c d k r p : ℝ}
    (balance : a + b = c + d)
    (inter : (k-r)^2 + c ≤ p) (union : (k+r)^2 + d ≤ p) :
    2 * r^2 ≤ (p - (k^2 + a)) + (p - (k^2 + b)) := by
  linarith

/-- Sum the collision bound over selectors and all prefix lengths. -/
theorem total {I : Type*} (s : Finset I) (r A B : I → ℝ) {L δ : ℝ}
    (pair : ∀ i ∈ s, 2 * (r i)^2 ≤ A i + B i)
    (one : ∑ i ∈ s, A i ≤ 2 * δ * L)
    (two : ∑ i ∈ s, B i ≤ 2 * δ * L) :
    ∑ i ∈ s, (r i)^2 ≤ 2 * δ * L := by
  have t := Finset.sum_le_sum pair
  rw [← Finset.mul_sum, Finset.sum_add_distrib] at t
  linarith

#print axioms vertexLoss
#print axioms stepLoss
#print axioms collision
#print axioms total

end GapFaces
