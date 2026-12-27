import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Finset.SymmDiff

/- The target and columns below live in the quotient by the
   permanently enabled columns, as in (13). -/
namespace CommonCut
open Finset
open scoped symmDiff

variable {ι V : Type} [DecidableEq ι] [AddCommGroup V]

theorem binaryDiff (v : ι → V) (two : ∀ x : V, x + x = 0)
    (s t : Finset ι) :
    ∑ i ∈ s ∆ t, v i = (∑ i ∈ s, v i) + ∑ i ∈ t, v i := by
  have a : (s \ t) ∪ (s ∩ t) = s := by ext i; simp; tauto
  have b : (t \ s) ∪ (s ∩ t) = t := by ext i; simp; tauto
  have ha : Disjoint (s \ t) (s ∩ t) := by
    rw [disjoint_left]; simp; tauto
  have hb : Disjoint (t \ s) (s ∩ t) := by
    rw [disjoint_left]; simp; tauto
  have hc : Disjoint (s \ t) (t \ s) := by
    rw [disjoint_left]; simp; tauto
  have sa := sum_union (f := v) ha
  have sb := sum_union (f := v) hb
  rw [a] at sa
  rw [b] at sb
  change (∑ i ∈ (s \ t) ∪ (t \ s), v i) = _
  rw [sum_union hc, sa, sb, add_add_add_comm, two, add_zero]

/-- The yes premise after eliminating representations using only the
first transversal. The no premise only needs single-mate switches.
No layer below the given one is queried. -/
theorem transversal (v w : ι → V) (u : V) (two : ∀ x : V, x + x = 0)
    (another : ∀ i : ι, ∃ j, j ≠ i)
    (yes : ∀ i j : ι, j ≠ i → ∃ t : Finset ι, j ∉ t ∧ u = w i + ∑ l ∈ t, v l)
    (no : ∀ i : ι, ∀ t : Finset ι, i ∉ t → u ≠ w i + ∑ l ∈ t, v l) :
    (∀ s : Finset ι, (∑ l ∈ s, v l) = 0 → s = ∅) ∧
    (∀ i : ι, w i = u + v i) := by
  have kernel : ∀ s : Finset ι, (∑ l ∈ s, v l) = 0 → s = ∅ := by
    intro s hs
    by_contra bad
    obtain ⟨i, hi⟩ := nonempty_iff_ne_empty.mpr bad
    obtain ⟨j, hj⟩ := another i
    obtain ⟨t, _, ht⟩ := yes i j hj
    have hit : i ∈ t := by by_contra miss; exact no i t miss ht
    have miss : i ∉ s ∆ t := by simp [mem_symmDiff, hi, hit]
    apply no i (s ∆ t) miss
    rw [binaryDiff v two, hs, zero_add]
    exact ht
  refine ⟨kernel, ?_⟩
  intro i
  obtain ⟨j, hj⟩ := another i
  obtain ⟨s, _, hs⟩ := yes i j hj
  have only : s = {i} := by
    ext l
    rw [mem_singleton]
    constructor
    · intro hl
      by_contra ne
      obtain ⟨t, miss, ht⟩ := yes i l ne
      have same := add_left_cancel (hs.symm.trans ht)
      have eq : s ∆ t = ∅ := kernel _ (by rw [binaryDiff v two, same, two])
      exact miss ((Finset.symmDiff_eq_empty.mp eq) ▸ hl)
    · rintro rfl
      by_contra miss
      exact no l s miss hs
  rw [only, sum_singleton] at hs
  rw [hs, add_assoc, two, add_zero]

end CommonCut

#print axioms CommonCut.binaryDiff
#print axioms CommonCut.transversal
