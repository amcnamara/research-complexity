import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Slots
open Finset

-- P, Z are the sums of selected singleton and unordered pair fields.
-- The identities do not require that those fields come from any law.
theorem fill (r p z P Z : ℝ) (hr : 1 < r) :
    z + r * (((r-1)*p-z)/r) = (r-1)*p ∧
    Z + r * (((r-1)*P - 2*Z)/r) +
      r*(r-1)/2 * (1 - 2*P/r + 2*Z/(r*(r-1))) = r*(r-1)/2 := by
  have hr' : r ≠ 0 := by linarith
  have h1 : r-1 ≠ 0 := by linarith
  constructor <;> field_simp
  ring

-- Global domination by the sum of the signal errors forces exactness
-- everywhere at contact, including the heights for unused copies.
theorem exact_graph {I J : Type} [Fintype I] [Fintype J]
    (signal : I → ℝ) (excess : J → ℝ) (total actual : ℝ)
    (hs : ∀ i, 0 ≤ signal i) (he : ∀ j, 0 ≤ excess j)
    (dom : actual + ∑ i, signal i + ∑ j, excess j ≤ total)
    (touch : total = actual) : (∀ i, signal i = 0) ∧ (∀ j, excess j = 0) := by
  classical
  have sz : 0 ≤ ∑ i, signal i := sum_nonneg fun i _ => hs i
  have ez : 0 ≤ ∑ j, excess j := sum_nonneg fun j _ => he j
  constructor
  · intro i
    have hi : signal i ≤ ∑ k, signal k :=
      single_le_sum (f := signal) (fun k _ => hs k) (mem_univ i)
    linarith [hs i]
  · intro j
    have hj : excess j ≤ ∑ k, excess k :=
      single_le_sum (f := excess) (fun k _ => he k) (mem_univ j)
    linarith [he j]

-- A single extra column coefficient (identically one) works for the
-- entire row, even when the two heights come from different vertices.
theorem rounded {J : Type} (row loss score : J → ℝ) (h t K E : ℝ)
    (bound : h ≤ t + K * E) (fit : ∀ j, row j = loss j - score j + h) :
    ∃ s : ℝ, 0 ≤ s ∧ ∀ j, row j + s = loss j - score j + t + K * E := by
  refine ⟨t + K * E - h, sub_nonneg.mpr bound, ?_⟩
  intro j
  rw [fit]
  ring

theorem binary_contact (pay s loss score t K E : ℝ)
    (hp : 0 ≤ pay) (hs : 0 ≤ s) (binary : E = 0) (maximizes : t = score)
    (fit : pay + s = loss - score + t + K * E) : 0 ≤ loss := by
  rw [binary, mul_zero] at fit
  linarith

#print axioms fill
#print axioms exact_graph
#print axioms rounded
#print axioms binary_contact
end Slots
