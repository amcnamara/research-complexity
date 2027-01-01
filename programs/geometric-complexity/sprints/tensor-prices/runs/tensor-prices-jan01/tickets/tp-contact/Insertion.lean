import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace PriceInsertion
open Finset

theorem inherit (total h phi q lam L loss : ℝ) :
    (total - h - phi) + (loss + (h - q)) + (phi + L*lam) =
    loss + (total - (q - L*lam)) := by ring

theorem inserted {I : Type*} [Fintype I] (center weight : I → ℝ)
    (L h : ℝ) (positive : 0 < L) (large : ∑ i, center i ≤ L) :
    0 ≤ 1 - ∑ i, center i / L ∧
    (∑ i, center i / L * (h + L * weight i)) +
      (1 - ∑ i, center i / L) * h = (∑ i, center i * weight i) + h := by
  constructor
  · simp only [div_eq_mul_inv, ← Finset.sum_mul]
    rw [← div_eq_mul_inv]
    exact sub_nonneg.mpr ((div_le_one positive).mpr large)
  · have split : ∀ i, center i / L * (h + L * weight i) =
        center i / L * h + center i * weight i := by
      intro i
      field_simp
      ring
    simp_rw [split]
    rw [sum_add_distrib, ← sum_mul]
    ring

theorem inside (h phi L lam : ℝ) (base : 0 ≤ h) (pos : 0 < L)
    (winner : h + phi ≤ 0) (branch : -L*lam ≤ phi) : 0 ≤ lam := by
  by_contra! contrary
  linarith [mul_neg_of_pos_of_neg pos contrary]

theorem inheritedContact (h phi q r : ℝ) (first : q ≤ h) (second : r ≤ phi)
    (win : max 0 (h + phi) = q + r) : h = q := by
  linarith [le_max_right (0:ℝ) (h + phi)]

theorem toggle (j : ℝ) :
    (1 - (j+1) + (j+1)*j/2) - (1 - j + j*(j-1)/2) = j-1 := by ring

theorem strictSeparation (s t test errorS errorT : ℝ)
    (low : s + 1 ≤ test) (high : test ≤ t)
    (smallS : errorS < 1/2) (smallT : -(1/2) < errorT) :
    s + 1/2 - test + errorS < 0 ∧ 0 < t + 1/2 - test + errorT := by
  constructor <;> linarith

#print axioms inherit
#print axioms inserted
#print axioms inside
#print axioms inheritedContact
#print axioms toggle
#print axioms strictSeparation
end PriceInsertion
