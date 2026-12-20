import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace UntaggedDerivative
open Finset

/-- Clip a real response by projection onto the interval [-K,K]. -/
def clip (K x : ℝ) : ℝ := min K (max (-K) x)

theorem clip_mono (K x y : ℝ) (h : x ≤ y) :
    clip K x ≤ clip K y ∧ clip K y - clip K x ≤ y - x := by
  unfold clip
  constructor
  · exact min_le_min le_rfl (max_le_max le_rfl h)
  · rcases le_total y (-K) with hy|hy
    · rw [max_eq_left hy, max_eq_left (h.trans hy)]
      linarith
    rw [max_eq_right hy]
    rcases le_total K (max (-K) x) with hx|hx
    · rw [min_eq_left hx]
      linarith [min_le_left K y]
    rw [min_eq_right hx]
    linarith [min_le_right K y, le_max_right (-K) x]

theorem clip_cov (K x y : ℝ) :
    (clip K x - clip K y)^2 ≤ (x-y)*(clip K x-clip K y) := by
  rcases le_total x y with h|h
  · obtain ⟨h₁,h₂⟩ := clip_mono K x y h
    nlinarith [mul_le_mul_of_nonneg_right h₂ (sub_nonneg.mpr h₁)]
  · obtain ⟨h₁,h₂⟩ := clip_mono K y x h
    nlinarith [mul_le_mul_of_nonneg_right h₂ (sub_nonneg.mpr h₁)]

/-- Recenter the pairwise bound at an arbitrary posterior. -/
theorem centered {I : Type*} (S : Finset I) (p f g : I → ℝ)
    (one : ∑ i ∈ S, p i = 1) :
    ∑ i ∈ S, ∑ j ∈ S, p i*p j*(f i-f j)*(g i-g j) =
      2*((∑ i ∈ S, p i*f i*g i) - (∑ i ∈ S, p i*f i)*(∑ j ∈ S, p j*g j)) := by
  have re (i j : I) : p i*p j*(f i-f j)*(g i-g j) =
    p i*f i*g i*p j - p i*f i*(p j*g j) - p i*g i*(p j*f j) + p i*(p j*f j*g j) := by ring
  simp_rw [re, sum_add_distrib, sum_sub_distrib, ← mul_sum, one, mul_one, ← sum_mul]
  rw [one]
  ring

/-- Parseval cost of higher interactions after contracting all but one leg. -/
theorem flags (k : ℕ) (r : ℝ) (hr : 0 ≤ r) (hu : r ≤ 1/2) :
    (k+2:ℝ)*r^(k+1) ≤ 2*r := by
  induction k with
  | zero => norm_num
  | succ k h =>
    rw [Nat.cast_succ, pow_succ _ (k+1)]
    have ht : ((k:ℝ)+1+2)*r ≤ k+2 := by
      nlinarith [Nat.cast_nonneg (α:=ℝ) k]
    nlinarith [mul_le_mul_of_nonneg_right ht (pow_nonneg hr (k+1))]

#print axioms clip_cov
#print axioms centered
#print axioms flags
end UntaggedDerivative
