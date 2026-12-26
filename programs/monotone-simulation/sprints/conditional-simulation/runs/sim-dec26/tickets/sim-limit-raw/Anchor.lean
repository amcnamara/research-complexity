import Mathlib.Data.Finset.Card
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace Anchor

/-- The edge containing the two fixed vertices has been removed.
    An edge is indexed by a nonempty set of free endpoints. -/
def full {I E : Type} (ends : E → Finset I) (x : E → Prop) (a : Finset I) :=
  ∀ e, ends e ⊆ a → x e

/-- Requiring the edges from the fixed vertices makes even singleton
    tests detect membership on a pure planted input. -/
theorem exact {I E : Type} (ends : E → Finset I)
    (anchor : ∀ i : I, ∃ e, ends e = {i}) (a s : Finset I) :
    full ends (fun e => ends e ⊆ s) a ↔ a ⊆ s := by
  constructor
  · intro h i hi
    obtain ⟨e, he⟩ := anchor i
    have small : ends e ⊆ a := by rw [he]; exact Finset.singleton_subset_iff.mpr hi
    have hs : ends e ⊆ s := h e small
    rw [he] at hs
    exact Finset.singleton_subset_iff.mp hs
  · exact fun h e he => he.trans h

theorem shrink {I E : Type} (ends : E → Finset I) (x : E → Prop)
    (a b : Finset I) (le : a ⊆ b) (h : full ends x b) : full ends x a :=
  fun e he => h e (he.trans le)

/-- Two petals share only edges present in the core. -/
theorem shared {I E : Type} [DecidableEq I] (ends : E → Finset I)
    (a b c : Finset I) (sun : a ∩ b = c)
    (e : E) (ha : ends e ⊆ a) (hb : ends e ⊆ b) : ends e ⊆ c := by
  rw [← sun]
  exact Finset.subset_inter ha hb

/-- The AND approximation is exact on the pure test before trimming. -/
theorem merge {I : Type} [DecidableEq I] (a b s : Finset I) :
    a ∪ b ⊆ s ↔ a ⊆ s ∧ b ⊆ s := by
  exact Finset.union_subset_iff

/-- Complete the two-sided comparison by considering the empty term. -/
theorem dichotomy (plant random approxP approxR err : ℝ)
    (loss : plant ≤ approxP + err) (extra : approxR ≤ random + err)
    (positive : 0 ≤ err) (low : 0 ≤ random) (high : plant ≤ 1)
    (split : approxP ≤ err ∨ approxR = 1) :
    plant ≤ random + 2*err := by
  rcases split with s|s <;> linarith

#print axioms exact
#print axioms shrink
#print axioms shared
#print axioms merge
#print axioms dichotomy

end Anchor
