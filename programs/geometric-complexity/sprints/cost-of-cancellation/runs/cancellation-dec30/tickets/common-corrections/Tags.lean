import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

namespace CommonCorrections

theorem opposite_identity (v : ℝ) : max 0 v - max 0 (-v) - v = 0 := by
  rcases le_total 0 v with h | h
  · rw [max_eq_right h, max_eq_left (by linarith)]
    linarith
  · rw [max_eq_left h, max_eq_right (by linarith)]
    linarith

/-- At a reference whose first slot is positive, use the unpassed
    part on the first gate and the passed part on the second. -/
theorem cancel_both (c g p n : ℝ) (balance : p-n = c) :
    g * (c-p) + g*n = 0 ∧ g*p + g*(-c-n) = 0 := by
  rw [← balance]
  constructor <;> ring

/-- All coordinates of a row can be recovered after dense mixing. -/
theorem dense_injective {ι : Type} [Fintype ι] (x : ι → ℝ)
    (ne : (3:ℝ) ≠ Fintype.card ι * (2:ℝ))
    (vanish : ∀ i, 3 * x i - 2 * ∑ j, x j = 0) :
    ∀ i, x i = 0 := by
  have eq : 3 * ∑ j, x j = (Fintype.card ι : ℝ) * (2 * ∑ j, x j) := by
    rw [Finset.mul_sum]
    exact (Finset.sum_congr rfl (fun i _ => sub_eq_zero.mp (vanish i))).trans
      (by simp)
  have z : (3 - (Fintype.card ι : ℝ) * 2) * ∑ j, x j = 0 := by
    rw [sub_mul, mul_assoc, eq, sub_self]
  have total := (mul_eq_zero.mp z).resolve_left (sub_ne_zero.mpr ne)
  intro i
  linarith [vanish i]

#print axioms opposite_identity
#print axioms cancel_both
#print axioms dense_injective
end CommonCorrections
