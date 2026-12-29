import Mathlib.Data.Nat.Basic

namespace Join

/-- One selected interval, of length at most eight. Values at unneeded
offsets are arbitrary. The two ranks at and above top bypass the tests. -/
def readWindow (start r top : Nat) (answers : Nat → Prop) : Prop :=
  top ≤ r ∨ ∃ i, i < 8 ∧ start + i ≤ r ∧ answers (start + i)

theorem selected {start r top : Nat} {F : Prop} {answers : Nat → Prop}
    (before : start ≤ r) (width : r < top → r < start + 8)
    (high : top ≤ r → F)
    (accept : r < top → F → answers r)
    (sound : ∀ t, t ≤ r → r < t + 8 → answers t → F) :
    readWindow start r top answers ↔ F := by
  constructor
  · rintro (hit | ⟨i, hi, hle, pass⟩)
    · exact high hit
    · by_cases ht : top ≤ r
      · exact high ht
      · have := width (by omega)
        exact sound (start + i) hle (by omega) pass
  · intro h
    by_cases ht : top ≤ r
    · exact Or.inl ht
    · have := width (by omega)
      right
      refine ⟨r - start, by omega, by omega, ?_⟩
      rw [Nat.add_sub_of_le before]
      exact accept (by omega) h

/-- 'last' is the parity of the last original block in the selected
interval. Only the opposite side may be released there. -/
def bit (live F released : Prop) (last side : Bool) : Prop :=
  live ∧ (F ∨ (released ∧ side ≠ last))

variable {live F released : Prop} {last current : Bool}

theorem both (nonempty : F → live) :
    (bit live F released last false ∧ bit live F released last true) ↔ F := by
  constructor
  · intro h
    have picked : bit live F released last last := by
      cases last
      · exact h.1
      · exact h.2
    exact picked.2.elim id (fun p => False.elim (p.2 rfl))
  · intro f
    exact ⟨⟨nonempty f, Or.inl f⟩, ⟨nonempty f, Or.inl f⟩⟩

theorem assigned (fail : ¬F) (info : released → current = last) :
    ¬ bit live F released last current := by
  rintro ⟨_, f | ⟨rel, opp⟩⟩
  · exact fail f
  · exact opp (info rel)

theorem overlap (ok : live) (fail : ¬F) :
    (¬bit live F released last false ∧ ¬bit live F released last true) ↔
    ¬released := by
  unfold bit
  cases last <;> simp [ok, fail]

#print axioms selected
#print axioms both
#print axioms assigned
#print axioms overlap

end Join
