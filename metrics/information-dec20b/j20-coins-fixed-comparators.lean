import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace FixedComparators
open Finset

theorem squares (t : ℕ) :
    (∑ j ∈ range t, (j:ℝ)^2) = t*(t-1:ℝ)*(2*t-1)/6 := by
  induction t with
  | zero => simp
  | succ t ih =>
    rw [sum_range_succ, ih, Nat.cast_succ]
    ring

theorem weighted (t : ℕ) :
    (∑ j ∈ range t, ((t:ℝ)-j)*j^2) = (t:ℝ)^2*((t:ℝ)^2-1)/12 := by
  induction t with
  | zero => simp
  | succ t ih =>
    rw [sum_range_succ, Nat.cast_succ]
    have h : ∀ j : ℕ, ((t:ℝ)+1-j)*j^2 = ((t:ℝ)-j)*j^2 + (j:ℝ)^2 :=
      fun j => by ring
    simp_rw [h]
    rw [sum_add_distrib, ih, squares]
    ring

/-- Loss from the lower-frequency packet changes by less than half
the high-frequency loss. -/
theorem slope (s high low : ℝ)
    (hh : s/36 ≤ 1-high) (hl : 1-low ≤ s/72) : s/72 ≤ low-high := by
  linarith

/-- A single precommitted threshold can affect only a short interval of offsets. -/
theorem offset (x y s a z d m : ℝ) (order : x ≤ y) (coeff : s/144 ≤ d)
    (lo : z-m ≤ a+d*x) (hi : a+d*y ≤ z+m) : s*(y-x) ≤ 288*m := by
  nlinarith [mul_nonneg (sub_nonneg.mpr coeff) (sub_nonneg.mpr order)]

theorem powers (k j a : ℝ) (hk : k ≠ 0) (hj : j ≠ 0)
    (ha : a ≠ 0) :
    1/(a*j) + 1/(a*k^2) = (1/j+1/k^2)/a := by
  field_simp; ring

#print axioms squares
#print axioms weighted
#print axioms slope
#print axioms offset
#print axioms powers
end FixedComparators
