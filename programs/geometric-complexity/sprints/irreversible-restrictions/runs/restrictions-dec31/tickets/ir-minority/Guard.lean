import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MinorityControl
open Finset

theorem hinge (a b : ℝ) : |max a 0 - max b 0| ≤ |a-b| := by
  have h := le_abs_self (a-b)
  have k := neg_le_abs (a-b)
  rcases le_total a 0 with ha | ha <;> rcases le_total b 0 with hb | hb
  · simp only [max_eq_right ha, max_eq_right hb, sub_self, abs_zero, abs_nonneg]
  · rw [max_eq_right ha, max_eq_left hb, abs_le]; constructor <;> linarith
  · rw [max_eq_left ha, max_eq_right hb, abs_le]; constructor <;> linarith
  · rw [max_eq_left ha, max_eq_left hb]

variable {I : Type*}

/-- Each component of the displaced price has this bound. -/
theorem budget (s : Finset I) (d x y : I → ℝ) (r : ℝ)
    (near : ∀ i ∈ s, |x i - y i| ≤ r) :
    |(∑ i ∈ s, d i * max (x i) 0) - ∑ i ∈ s, d i * max (y i) 0| ≤
      (∑ i ∈ s, |d i|) * r := by
  rw [← sum_sub_distrib, sum_mul]
  refine le_trans (abs_sum_le_sum_abs _ _) (sum_le_sum fun i hi => ?_)
  rw [← mul_sub, abs_mul]
  exact mul_le_mul_of_nonneg_left ((hinge _ _).trans (near i hi)) (abs_nonneg _)

/-- A family in the kernel cancels jointly when all gaps have one sign. -/
theorem vanish (s : Finset I) (d x : I → ℝ)
    (zero : (∑ i ∈ s, d i * x i) = 0) (a r : ℝ) (hr : r ≤ |a|)
    (near : ∀ i ∈ s, |x i - a| ≤ r) :
    (∑ i ∈ s, d i * max (x i) 0) = 0 := by
  rcases le_total 0 a with ha | ha
  · rw [abs_of_nonneg ha] at hr
    refine Eq.trans (sum_congr rfl fun i hi => ?_) zero
    have hx := (abs_le.mp (near i hi)).1
    rw [max_eq_left (show 0 ≤ x i by linarith)]
  · rw [abs_of_nonpos ha] at hr
    refine sum_eq_zero fun i hi => ?_
    have hx := (abs_le.mp (near i hi)).2
    rw [max_eq_right (show x i ≤ 0 by linarith), mul_zero]

/-- If the center is safely inside the domination region, the displaced
prices remain there. u and v are the two displacement costs in this row. -/
theorem guard (z u v a b C s r : ℝ) (pos : 0 < r) (scale : 0 ≤ C)
    (cost : (1+C)*r ≤ -z - C * s)
    (pre : u ≤ C * s) (post : v ≤ C * r)
    (first : a ≤ z+u) (last : b ≤ a+v) :
    a < 0 ∧ b < 0 := by
  constructor <;> nlinarith

/-- Equality of the full supports whenever every maximizing word in
either model has all protected labels off and the two readings agree there. -/
theorem transfer (x y : I → ℝ) (free : I → Prop) (i j : I)
    (left : ∀ u, x u ≤ x i) (right : ∀ u, y u ≤ y j)
    (agree : ∀ u, free u → x u = y u)
    (improveX : ∀ u, ¬free u → ∃ v, x u < x v)
    (improveY : ∀ u, ¬free u → ∃ v, y u < y v) :
    x i = y j := by
  have fi : free i := by
    by_contra h
    obtain ⟨v, hv⟩ := improveX i h
    exact not_lt.mpr (left v) hv
  have fj : free j := by
    by_contra h
    obtain ⟨v, hv⟩ := improveY j h
    exact not_lt.mpr (right v) hv
  exact le_antisymm ((agree i fi).le.trans (right i)) ((agree j fj).ge.trans (left j))

#print axioms hinge
#print axioms budget
#print axioms vanish
#print axioms guard
#print axioms transfer

end MinorityControl
