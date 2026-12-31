import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

namespace Contacts
open Finset

variable {X I J : Type*} [Fintype X] [Fintype I] [Fintype J]

/-- A coefficient can be positive only at a contact. -/
theorem side (a t : I → X → ℝ) (A : X → ℝ)
    (below : ∀ i x, a i x ≤ A x)
    (touch : ∀ i x, 0 < t i x → a i x = A x)
    (balanced : ∀ i, ∑ x, t i x * a i x = 0) :
    ∑ x, (∑ i, t i x) * A x ≤ 0 := by
  calc
    _ = ∑ x, ∑ i, t i x * A x := by simp only [sum_mul]
    _ ≤ ∑ x, ∑ i, t i x * a i x := by
      apply sum_le_sum
      intro x _
      apply sum_le_sum
      intro i _
      rcases le_or_gt (t i x) 0 with h | h
      · exact mul_le_mul_of_nonpos_left (below i x) h
      · rw [touch i x h]
    _ = 0 := by rw [sum_comm]; simp [balanced]

/-- The two actual maxima can vary. Joint cancellation removes the offset. -/
theorem obstruction (a t : I → X → ℝ) (b s : J → X → ℝ) (A B h : X → ℝ)
    (ap : ∀ i x, a i x ≤ A x) (bp : ∀ j x, b j x ≤ B x)
    (atp : ∀ i x, 0 < t i x → a i x = A x)
    (btp : ∀ j x, 0 < s j x → b j x = B x)
    (ab : ∀ i, ∑ x, t i x * a i x = 0)
    (bb : ∀ j, ∑ x, s j x * b j x = 0)
    (cancel : ∀ x, ∑ j, s j x = -(∑ i, t i x))
    (value : ∀ x, h x = A x - B x)
    (test : 0 < ∑ x, (∑ i, t i x) * h x) : False := by
  have p := side a t A ap atp ab
  have q := side b s B bp btp bb
  simp only [cancel, neg_mul, sum_neg_distrib] at q
  simp only [value, mul_sub, sum_sub_distrib] at test
  linarith

/-- Strict midpoint deficit remains after adding any convex offset.
The indicated reading cannot be tight at both endpoints. -/
theorem midpoint (x y m bx byval bm ax ay am : ℝ)
    (gap : 2 * m < x + y) (conv : 2 * bm ≤ bx + byval)
    (aff : ax + ay = 2 * am) (le : am ≤ m + bm)
    (left : ax = x + bx) (right : ay = y + byval) : False := by
  linarith

#print axioms obstruction
#print axioms midpoint
end Contacts
