import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! The orientation of one private outside pair can be read from a
    weighted list even when individual coefficients have no size bound. -/
namespace SharedCurvature
open Finset

/-- Extend a separately affine function from three corners. -/
theorem fourth (a b c d L : ℝ) (aff : d + a = b + c)
    (ha : |a| ≤ L) (hb : |b| ≤ L) (hc : |c| ≤ L) : |d| ≤ 3*L := by
  rw [abs_le] at *
  constructor <;> linarith

/-- A corner that is strict for one pattern is tied for every
    opposite pattern when all other pairs are neutral. -/
theorem disagreement (val beta cost best : ℝ)
    (current : |val - beta| ≤ cost)
    (opposite : |val| ≤ best) (least : best ≤ cost) :
    |beta| ≤ 2*cost := by
  rw [abs_le] at *
  constructor <;> linarith

/-- Read the correct sign from the fixed preferred pattern of each
    record. Only the weighted cost is small. -/
theorem predicts {I : Type*} [Fintype I] (w beta cost : I → ℝ)
    (sigma : I → ℝ) (positive : ∀ j, 0 ≤ w j)
    (ok : ∀ j, 0 ≤ cost j)
    (sign : ∀ j, sigma j = 1 ∨ sigma j = -1)
    (wrong : ∀ j, sigma j = -1 → |beta j| ≤ 2*cost j)
    (enough : 4*(∑ j, w j * cost j) < ∑ j, w j * beta j) :
    0 < ∑ j, w j * (beta j * sigma j) := by
  have h : (∑ j, w j * beta j) - 4*(∑ j, w j * cost j) ≤
      ∑ j, w j * (beta j * sigma j) := by
    rw [mul_sum, ← sum_sub_distrib]
    refine sum_le_sum (fun j _ => ?_)
    calc
      w j * beta j - 4*(w j * cost j)
          = w j * (beta j - 4*cost j) := by ring
      _ ≤ w j * (beta j * sigma j) := by
        apply mul_le_mul_of_nonneg_left _ (positive j)
        rcases sign j with sp | sn
        · rw [sp]
          linarith [ok j]
        · rw [sn]
          linarith [(abs_le.mp (wrong j sn)).2]
  linarith

/-- At the neutral setting a small coefficient leaves the payment
    of at least half the original strict unit to the difference. -/
theorem remainder (actual child beta cost : ℝ)
    (unit : 3/4 ≤ actual) (light : child - beta ≤ cost)
    (tiny : cost ≤ 1/16) (small : beta ≤ 1/4) :
    7/16 ≤ actual - child := by
  linarith

#print axioms fourth
#print axioms disagreement
#print axioms predicts
#print axioms remainder
end SharedCurvature
