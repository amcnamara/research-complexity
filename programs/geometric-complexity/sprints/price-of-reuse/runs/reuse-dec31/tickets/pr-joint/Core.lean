import Mathlib.Data.Finset.Card
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

/-! Retention of actual recipients in a minimizing cut and independent
columns after restricting to the same paired coordinates. -/
namespace JointCore
open Finset

/-- Compare the minimizing cut to the cut putting all recipients inside. -/
theorem retained {I : Type*} [DecidableEq I] (allSrc X active : Finset I)
    (quota cap width : ℕ) (hq : 0 < quota)
    (hx : X ⊆ allSrc) (ha : active ⊆ allSrc)
    (hcost : quota * (allSrc.card - X.card) ≤ cap * width)
    (hmargin : cap * width + quota * cap ≤ quota * active.card) :
    cap ≤ (active ∩ X).card := by
  have hu := card_le_card (union_subset ha hx)
  have hc := card_union_add_card_inter active X
  have h : active.card ≤ (allSrc.card - X.card) + (active ∩ X).card := by omega
  have h' := Nat.mul_le_mul_left quota h
  rw [Nat.mul_add] at h'
  exact Nat.le_of_mul_le_mul_left (by omega : quota * cap ≤ quota * (active ∩ X).card) hq

variable {I : Type*} [DecidableEq I]

/-- The two indexed data bits turn on at the start precisely for their pair. -/
theorem tag (e : Finset I) (i j : I) (hne : i ≠ j) (he : e.card = 2) :
    (i ∈ e ∧ j ∈ e) ↔ ({i,j} : Finset I) = e := by
  constructor
  · rintro ⟨hi,hj⟩
    apply eq_of_subset_of_card_le
    · exact insert_subset hi (singleton_subset_iff.mpr hj)
    · rw [he]
      simp [hne]
  · intro h
    rw [← h]
    simp

/-- Independence via rows in the common set. Values may vary across
blocks and columns. This concerns the original nonnegative entries. -/
theorem independent {J R : Type*} [Fintype J] [DecidableEq J]
    (Y : R → J → ℝ) (row : J → R) (weights : J → ℝ)
    (hon : ∀ j, 1 ≤ Y (row j) j)
    (hoff : ∀ j k, j ≠ k → Y (row j) k = 0)
    (rel : ∀ r, ∑ k : J, Y r k * weights k = 0) : ∀ j, weights j = 0 := by
  intro j
  have h := rel (row j)
  rw [sum_eq_single j] at h
  · exact (mul_eq_zero.mp h).resolve_left (by linarith [hon j])
  · intro k _ hk
    rw [hoff j k (Ne.symm hk), zero_mul]
  · simp

#print axioms retained
#print axioms tag
#print axioms independent
end JointCore
