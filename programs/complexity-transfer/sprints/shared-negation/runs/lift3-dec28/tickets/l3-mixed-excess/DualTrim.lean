import Mathlib.Data.Finset.SymmDiff
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.ZMod.Basic

namespace Trim

open Finset

variable {V : Type} [DecidableEq V]

/-- An isolated matched pair with even contribution can be
    erased. This includes the case that both contributions are one. -/
theorem erasePair (s : Finset V) (p : V → ZMod 2) (a b : V)
    (ha : a ∈ s) (hb : b ∈ s) (ne : b ≠ a)
    (agree : p a + p b = 0) :
    ∑ x ∈ (s.erase a).erase b, p x = ∑ x ∈ s, p x := by
  have hm : b ∈ s.erase a := Finset.mem_erase.mpr ⟨ne,hb⟩
  calc
    _ = (p a + p b) + ∑ x ∈ (s.erase a).erase b, p x := by rw [agree, zero_add]
    _ = ∑ x ∈ s, p x := by
      rw [add_assoc, add_sum_erase _ p hm, add_sum_erase _ p ha]

/-- If the neighbor transmits at most one nonzero value, a retained
    slope supported on this block is zero or that value. -/
theorem narrow {B : Type} [Zero B] (legal : B → Prop) (target : B)
    (thin : ∀ b, legal b → b ≠ 0 → b = target)
    (pair : B × B) (h : legal pair.1) (single : pair.2 = 0) :
    pair = (0,0) ∨ pair = (target,0) := by
  by_cases z : pair.1 = 0
  · exact .inl (Prod.ext z single)
  · exact .inr (Prod.ext (thin _ h z) single)

/-- Detecting the absence of a surviving violated equation uses
    only the complements of its individual legality predicates. -/
theorem complement {I : Type} (legal : I → Prop) (conflicts : I → Prop) :
    (¬ ∃ i, legal i ∧ conflicts i) ↔ (∀ i, conflicts i → ¬legal i) := by
  constructor
  · exact fun h i hi hl => h ⟨i, hl, hi⟩
  · rintro h ⟨i, hl, hi⟩
    exact h i hi hl

#print axioms erasePair
#print axioms narrow
#print axioms complement
end Trim
