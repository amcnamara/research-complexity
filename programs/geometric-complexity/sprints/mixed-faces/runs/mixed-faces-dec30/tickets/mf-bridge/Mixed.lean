import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Mixed
open Finset

/-- Relative to any intended word, even counting every selected row's correction,
    a different selector count loses. Here r is the number of active selectors. -/
theorem otherCount (r k e : ℝ) (hr : r = 0 ∨ 2 ≤ r) (he : 0 ≤ e)
    (hk : 16 * e < k) :
    k * (1 - (r - 1)^2) + (1 + 2*r + r*(r-1)/2)*e < k - 3*e := by
  have h : 1 + 2*r + r*(r-1)/2 + 3 ≤ 9*(r-1)^2 := by
    rcases hr with h | h
    · subst r
      norm_num
    · nlinarith [sq_nonneg (r-2)]
  have h' : 1 ≤ (r - 1)^2 := by
    rcases hr with h | h
    · subst r
      norm_num
    · nlinarith [sq_nonneg (r-2)]
  have pos : 0 < (r - 1)^2 := by linarith
  nlinarith [mul_le_mul_of_nonneg_right h he,
    mul_lt_mul_of_pos_right hk pos, mul_nonneg he pos.le]

theorem clipCore (z u : ℝ) (h : |z| < u) :
    max (z + u) 0 - max (z - u) 0 - u = z := by
  rcases abs_lt.mp h with ⟨hl, hu⟩
  rw [max_eq_left (by linarith : 0 ≤ z+u), max_eq_right (by linarith : z-u ≤ 0)]
  ring

theorem transferOne (x y q z r : ℝ) (h : x = q) :
    (z-r)*x*y + (q*r)*y = z*x*y := by
  subst x
  ring

/-- The two strict read gaps have equal bits at both flag values. -/
theorem bitRead (u b v L : ℝ) (hu : 0 < u) (hb : b = 0 ∨ b = u)
    (h : |v| < L*u) :
    let c := L*(2*b-u)
    (v+c > 0 ↔ c > 0) ∧ c ≠ 0 ∧ v+c ≠ 0 ∧
      max (v+c) 0 - max c 0 = if b = 0 then 0 else v := by
  rcases abs_lt.mp h with ⟨hl,hh⟩
  dsimp only
  rcases hb with hb | hb
  · subst b
    have a : v + L*(2*0-u) < 0 := by linarith
    have d : L*(2*0-u) < 0 := by linarith
    rw [max_eq_right a.le, max_eq_right d.le, if_pos rfl, sub_self]
    exact ⟨iff_of_false (not_lt.mpr a.le) (not_lt.mpr d.le), d.ne, a.ne, rfl⟩
  · subst b
    have a : 0 < v + L*(2*u-u) := by linarith
    have d : 0 < L*(2*u-u) := by linarith
    rw [max_eq_left a.le, max_eq_left d.le, if_neg hu.ne', add_sub_cancel_right]
    exact ⟨iff_of_true a d, d.ne', a.ne', rfl⟩

/-- Sum the actual surviving switch terms on a row. The scale slope h and
    the mask-control slopes g can be arbitrary. -/
theorem netRow {I J : Type*} (s : Finset I) (t : Finset J)
    (x z : I → ℝ) (y v g : J → ℝ) (h : ℝ) :
    (∑ i ∈ s, x i * (z i + h)) - (∑ i ∈ s, x i)*h +
      (∑ j ∈ t, ((-y j)*(v j + g j) + y j*g j)) =
      (∑ i ∈ s, x i*z i) - ∑ j ∈ t, y j*v j := by
  simp_rw [mul_add, sum_add_distrib, ← sum_mul, neg_mul, sum_neg_distrib]
  ring

#print axioms otherCount
#print axioms clipCore
#print axioms transferOne
#print axioms bitRead
#print axioms netRow
end Mixed
