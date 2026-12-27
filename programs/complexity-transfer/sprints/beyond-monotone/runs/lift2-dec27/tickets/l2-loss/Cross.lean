import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.ZMod.Basic

namespace Loss
open Finset

/-- Leaf form of the forest condition. It applies to the edges that could
possibly change under an edit to one source table. -/
def Forest {W H : Type*} (star : W → Finset H) (support : H → Prop) : Prop :=
  ∀ S : Finset H, S.Nonempty → (∀ i ∈ S, support i) →
    ∃ w i, i ∈ S ∧ i ∈ star w ∧ ∀ j ∈ S, j ∈ star w → j = i

/-- Only vertices incident to the support need preserve their parity.
The two edge assignments can be nonlinear functions of either input. -/
theorem forest_edit {W H : Type*} [Fintype H] (star : W → Finset H)
    (support : H → Prop) (a b : H → ZMod 2)
    (acyclic : Forest star support)
    (outside : ∀ i, ¬ support i → a i = b i)
    (equal : ∀ w, (∃ i ∈ star w, support i) →
      (∑ j ∈ star w, a j) = ∑ j ∈ star w, b j) :
    a = b := by
  classical
  funext h
  by_contra ne
  let S := univ.filter (fun i => a i ≠ b i)
  have mem (i) : i ∈ S ↔ a i ≠ b i := by simp [S]
  have sub : ∀ i ∈ S, support i := by
    intro i hi
    exact Classical.byContradiction fun hn => (mem i).mp hi (outside i hn)
  obtain ⟨w,i,hi,iw,one⟩ := acyclic S ⟨h,(mem h).mpr ne⟩ sub
  have eq : ∑ j ∈ star w, (a j - b j) = 0 := by
    rw [sum_sub_distrib, equal w ⟨i, iw, sub i hi⟩, sub_self]
  rw [sum_eq_single_of_mem i iw (fun j hj ji =>
    sub_eq_zero.mpr (Classical.byContradiction fun hn =>
      ji (one j ((mem j).mpr hn) hj)))] at eq
  exact (mem i).mp hi (sub_eq_zero.mp eq)

abbrev Pair := Bool × Bool
def ip (u v : Pair) := (u.1 && v.1) ^^ (u.2 && v.2)
def unit (a : Bool) : Pair := (!a, a)

theorem index_read : ∀ (a : Bool) (v : Pair),
    ip (unit a) v = (if a then v.2 else v.1) := by decide

/-- At most two distinct readers can see the same two words change. -/
theorem two_readers : ∀ (a b c u v : Pair),
    ip a u ≠ ip a v → ip b u ≠ ip b v → ip c u ≠ ip c v →
    a = b ∨ a = c ∨ b = c := by decide

/-- For different letters, crossing the two flat tables gives one Bob
word reproducing the first read at u and the second read at v. -/
def Crosses (a b u v : Pair) : Prop :=
  ∃ t, ip a t = ip a u ∧ ip b t = ip b v

theorem distinct_of_cross {a b u v : Pair}
    (sw : ip a u ≠ ip a v) (h : Crosses a b u v) : a ≠ b := by
  obtain ⟨t, ht, ht'⟩ := h
  intro e
  subst b
  exact sw (ht.symm.trans ht')

theorem missing_letter (a b c u v : Pair)
    (ab : Crosses a b u v) (ac : Crosses a c u v) (bc : Crosses b c u v) :
    ¬ (ip a u ≠ ip a v ∧ ip b u ≠ ip b v ∧ ip c u ≠ ip c v) := by
  rintro ⟨ha,hb,hc⟩
  rcases two_readers a b c u v ha hb hc with eq | eq | eq
  · exact distinct_of_cross ha ab eq
  · exact distinct_of_cross ha ac eq
  · exact distinct_of_cross hb bc eq

#print axioms forest_edit
#print axioms index_read
#print axioms two_readers
#print axioms missing_letter
end Loss
