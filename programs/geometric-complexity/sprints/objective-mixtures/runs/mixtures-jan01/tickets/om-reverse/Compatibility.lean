import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Powerset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

/-! The geometric and Farkas premises for the count are justified in
compatibility.md. Here one slack is indexed by each feasible choice
of minimal support. -/
namespace Compatibility
open Finset

variable {ι X : Type*} [DecidableEq ι]

def small (B : Finset ι) (r : ℕ) :=
  (range (r+1)).biUnion (fun j => B.powersetCard j)

theorem small_mem {B S : Finset ι} {r : ℕ} :
    S ∈ small B r ↔ S ⊆ B ∧ S.card ≤ r := by
  unfold small
  simp only [mem_biUnion, mem_range, mem_powersetCard]
  constructor
  · rintro ⟨j, hj, hsub, he⟩
    exact ⟨hsub, by omega⟩
  · rintro ⟨hsub, hc⟩
    exact ⟨S.card, by omega, hsub, rfl⟩

theorem small_card (B : Finset ι) (r : ℕ) :
    (small B r).card = ∑ j ∈ range (r+1), B.card.choose j := by
  unfold small
  rw [card_biUnion]
  · simp only [card_powersetCard]
  · intro i _ j _ hij
    refine disjoint_left.mpr ?_
    intro S h1 h2
    exact hij ((mem_powersetCard.mp h1).2.symm.trans (mem_powersetCard.mp h2).2)

/-- B is the entire list, A the retained old list. Every selected support
has size at most r, touches a new row and cuts its assigned point. No one
slack may have negative sum on two of the points, by midpoint feasibility. -/
theorem incremental_charge (A B : Finset ι) (Y : Finset X) (r : ℕ)
    (cert : X → Finset ι) (slack : Finset ι → X → ℝ) (hab : A ⊆ B)
    (size : ∀ x ∈ Y, cert x ⊆ B ∧ (cert x).card ≤ r)
    (fresh : ∀ x ∈ Y, ¬cert x ⊆ A)
    (cut : ∀ x ∈ Y, slack (cert x) x < 0)
    (mid : ∀ x ∈ Y, ∀ y ∈ Y, x ≠ y → 0 ≤ slack (cert x) x + slack (cert x) y) :
    Y.card + (∑ j ∈ range (r+1), A.card.choose j) ≤
      ∑ j ∈ range (r+1), B.card.choose j := by
  have H : Y.card ≤ (small B r \ small A r).card := by
    apply card_le_card_of_injOn cert
    · intro x hx
      exact mem_sdiff.mpr ⟨small_mem.mpr (size x hx),
        fun h => fresh x hx (small_mem.mp h).1⟩
    · intro x hx y hy he
      by_contra ne
      have h := mid x hx y hy ne
      rw [he] at h
      have hh := cut x hx
      rw [he] at hh
      linarith [cut y hy]
  have hsub : small A r ⊆ small B r := by
    intro S h
    obtain ⟨hs, hc⟩ := small_mem.mp h
    exact small_mem.mpr ⟨hs.trans hab, hc⟩
  rw [← small_card, ← small_card]
  exact (Nat.add_le_add_right H _).trans (card_sdiff_add_card_eq_card hsub).le

/-- A pair of distinct sign words coincides in at most p-1 positions.
After clearing 2 p^2, this is the strict midpoint norm bound. -/
theorem midpoint_mass {p j : ℕ} (h : j < p) :
    (2*p + 1) * j < 2*p^2 := by
  nlinarith [Nat.mul_le_mul_left (2*p + 1) (show j + 1 ≤ p from h)]

#print axioms small_mem
#print axioms small_card
#print axioms incremental_charge
#print axioms midpoint_mass
end Compatibility
