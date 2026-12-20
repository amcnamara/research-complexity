import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Defs
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Lemmas
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace HiddenSignals

/-- Fixing a nonfull block cancels the pole in the count conversion. -/
theorem cancel (n k q v p : ℝ) (h : k < n) :
    n*(1-q)*v/(n-k) * ((n-k)*p) = n*(1-q)*v*p := by
  have h0 := ne_of_gt (sub_pos.mpr h)
  field_simp
  ring

/-- In a balanced slice, swapping an untouched pair
annihilates the entire cross term. -/
theorem swapZero {ι : Type*} [Fintype ι] (e : Equiv.Perm ι)
    (f : ι → ℝ) (hs : ∀ i, f (e i) = - f i) : ∑ i, f i = 0 := by
  have h : ∑ i, f (e i) = ∑ i, f i := Equiv.sum_comp e f
  simp_rw [hs] at h
  rw [Finset.sum_neg_distrib] at h
  linarith

/-- A second-moment estimate after exposing the initial pairs.
No independence of the initial product and the residue is assumed. -/
theorem residual (c a b r : ℝ) (hc : c^2 ≤ a*b)
    (ha : a ≤ 1) (hb : 0 ≤ b) (hr : b ≤ r^2) (hr0 : 0 ≤ r) :
    |c| ≤ r := by
  have h : c^2 ≤ r^2 := hc.trans ((mul_le_of_le_one_left hb ha).trans hr)
  nlinarith [sq_abs c]

/-- Accuracy at two permutations forces near-unit acceptance on
the sparse count event of the first. -/
theorem sparseHit (p t ε : ℝ) (h1 : 1-p ≤ ε) (h2 : p-t ≤ ε)
    (he : ε ≤ 1/16) : 7/8 ≤ t := by
  linarith

/-- On a transcript with coordinate likelihood ratios a,b, a positive
deficit of their product is charged to their separate deficits. -/
theorem deficit (a b : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) :
    max (1-a*b) 0 ≤ max (1-a) 0 + max (1-b) 0 := by
  apply max_le
  · rcases le_total a 1 with h | h
    · have h' := mul_le_mul_of_nonneg_left (le_max_left (1-b) 0) ha
      have h'' := mul_le_of_le_one_left (le_max_right (1-b) 0) h
      nlinarith [le_max_left (1-a) 0]
    · nlinarith [mul_le_mul_of_nonneg_right h hb, le_max_right (1-a) 0,
                 le_max_left (1-b) 0]
  · exact add_nonneg (le_max_right _ _) (le_max_right _ _)

#print axioms deficit
#print axioms cancel
#print axioms swapZero
#print axioms residual
#print axioms sparseHit
end HiddenSignals
