import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Finset.Card

namespace LocalSlope

open Finset
variable {I G : Type} [DecidableEq I] [AddCommGroup G]

/-- Every alternative other than u has been refuted. -/
def direct (ok : G → Prop) (u : G) : Prop := ∀ x, ok x → x = u

theorem direct_exists (ok : G → Prop)
    (unique : ∀ x y, ok x → ok y → x = y) : ∃ u, direct ok u := by
  by_cases h : ∃ x, ok x
  · obtain ⟨x, hx⟩ := h
    exact ⟨x, fun y hy => unique y x hy hx⟩
  · exact ⟨0, fun y hy => (h ⟨y, hy⟩).elim⟩

/-- The group consists of sites in the same layer.
    trim removes padding coordinates after recovery. -/
def offered (s : Finset I) (i : I) (ok : I → G → Prop)
    (trim : I → G → G) (guess u : G) : Prop :=
  direct (ok i) u ∨ ∃ f : I → G,
    (∀ j ∈ s.erase i, direct (ok j) (f j)) ∧
      trim i (guess - ∑ j ∈ s.erase i, f j) = u

/-- A true witness forbids false flags, even with arbitrarily many
    sites having nonunique or uncomputed direct contributions. -/
theorem sound {s : Finset I} {i : I} (hi : i ∈ s)
    (ok : I → G → Prop) (trim : I → G → G) (w : I → G)
    (valid : ∀ j ∈ s, ok j (w j)) (fixed : trim i (w i) = w i)
    (u : G) (flag : offered s i ok trim (∑ j ∈ s, w j) u) : u = w i := by
  rcases flag with h | ⟨f, hf, h⟩
  · exact (h (w i) (valid i hi)).symm
  · have e : (∑ j ∈ s.erase i, f j) = ∑ j ∈ s.erase i, w j := by
      apply sum_congr rfl
      intro j hj
      exact (hf j hj (w j) (valid j (mem_of_mem_erase hj))).symm
    rw [e, ← add_sum_erase s w hi, add_sub_cancel_right, fixed] at h
    exact h.symm

/-- At most one exceptional site suffices to supply each missing flag
    for every guess, without requiring the exception to be named. -/
theorem supply (s : Finset I) (i : I)
    (ok : I → G → Prop) (trim : I → G → G) (guess : G)
    (h : ∀ j ∈ s.erase i, (∀ x y, ok i x → ok i y → x = y) ∨
      (∀ x y, ok j x → ok j y → x = y)) :
    ∃ u, offered s i ok trim guess u := by
  classical
  by_cases a : ∀ x y, ok i x → ok i y → x = y
  · obtain ⟨u, hu⟩ := direct_exists _ a
    exact ⟨u, Or.inl hu⟩
  · have ex (j : I) : ∃ v, j ∈ s.erase i → direct (ok j) v := by
      by_cases hj : j ∈ s.erase i
      · obtain ⟨v, hv⟩ := direct_exists _ ((h j hj).resolve_left a)
        exact ⟨v, fun _ => hv⟩
      · exact ⟨0, fun k => (hj k).elim⟩
    let f := fun j => Classical.choose (ex j)
    exact ⟨_, Or.inr ⟨f, fun j hj => Classical.choose_spec (ex j) hj, rfl⟩⟩

#print axioms direct_exists
#print axioms sound
#print axioms supply
end LocalSlope
