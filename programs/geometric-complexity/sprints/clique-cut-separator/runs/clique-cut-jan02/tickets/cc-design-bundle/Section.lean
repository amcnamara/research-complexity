import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Arithmetic of a representative substitution. All costs are in one
    common positive unit. The outside part can have either sign. -/
namespace BundleSection
open Finset

/-- Pay each positive outside discrepancy once. The incoming section
    already carries the subtractions of both children. -/
theorem twoEndpoints {I : Type*} [Fintype I] (U : Finset I)
    (cross left right : I → ℝ) (offset raw lo hi prev next p q : ℝ)
    (weight : p+q = 1)
    (bill : p*lo+q*hi-raw+prev+
      ∑ i, max (p*left i+q*right i-cross i) 0 ≤ next) :
    p*(offset+lo-next+∑ i ∈ U, left i) +
    q*(offset+hi-next+∑ i ∈ U, right i) ≤
    offset+raw-prev+∑ i ∈ U, cross i := by
  have h : ∑ i ∈ U, (p*left i+q*right i-cross i) ≤
      ∑ i, max (p*left i+q*right i-cross i) 0 := by
    apply le_trans (b := ∑ i ∈ U, max (p*left i+q*right i-cross i) 0)
    · exact sum_le_sum fun i _ => le_max_left _ _
    · exact sum_le_sum_of_subset_of_nonneg (subset_univ _) fun _ _ _ => le_max_right _ _
  rw [sum_sub_distrib, sum_add_distrib, ← mul_sum, ← mul_sum] at h
  have shift := congrArg (fun x : ℝ => x*(offset-next)) weight
  dsimp at shift
  linarith

/-- Substituting uniformly valid weighted comparisons does not require
    keeping both histories when their concluding lower bound is shared. -/
theorem compose (p q x y z lower : ℝ) (hp : 0 ≤ p) (hq : 0 ≤ q)
    (one : p+q = 1) (bill : p*x+q*y ≤ z)
    (left : lower ≤ x) (right : lower ≤ y) : lower ≤ z := by
  have same : p*lower + q*lower = lower := by rw [← add_mul, one, one_mul]
  linarith [mul_le_mul_of_nonneg_left left hp, mul_le_mul_of_nonneg_left right hq]

/-- If all sections at this count differ by at most one local error,
    the debt bound grows additively through arbitrary tree shapes. -/
theorem additive (p q d e a b gapL gapR prev : ℝ)
    (hp : 0 ≤ p) (hq : 0 ≤ q) (one : p+q = 1)
    (left : gapL ≤ e) (right : gapR ≤ e) (earlier : prev ≤ a+b)
    (paid : d ≤ p*gapL+q*gapR+prev) : d ≤ e+a+b := by
  have same : p*e+q*e = e := by rw [← add_mul, one, one_mul]
  linarith [mul_le_mul_of_nonneg_left left hp, mul_le_mul_of_nonneg_left right hq]

/-- Cancellation in the rank-one fixture.  Weight-count offsets (P)
    must be kept even after the mixed coefficient cancels. -/
theorem exposed (K t u x y X Y P : ℝ)
    (f : ℝ → ℝ → ℝ → ℝ)
    (atU : f u x X = x^2/2 - y*x + K*(u-t)*X - K*P*u)
    (atT : f t y Y = y^2/2 - y*y + K*(t-t)*Y - K*P*t) :
    f u x X - f t y Y = (x-y)^2/2 + K*(u-t)*(X-P) := by
  rw [atU, atT]
  ring

#print axioms twoEndpoints
#print axioms compose
#print axioms additive
#print axioms exposed
end BundleSection
