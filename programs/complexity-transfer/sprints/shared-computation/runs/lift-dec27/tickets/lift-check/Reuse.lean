/- Each literal is represented by the bit that makes it false.
   The row representative need only agree with the actual row on the clause. -/
namespace LiftCheck

variable {I M : Type}
abbrev Clause (I : Type) := I → Bool → Prop
abbrev Row (I M : Type) := I → M
abbrev Tables (I M : Type) := I → M → Bool

def Agree (C : Clause I) (s a : Row I M) :=
  ∀ i d, C i d → s i = a i

def FalseOn (C : Clause I) (a : Row I M) (b : Tables I M) :=
  ∀ i d, C i d → b i (a i) = d

-- The column predicate depends on the entire class, never on the arriving row.
def Entry (A : Row I M → Prop) (C : Clause I) (s a : Row I M) (b : Tables I M) :=
  (A a ∧ Agree C s a) ∧ ∀ r, A r → Agree C s r → FalseOn C r b

variable {A : Row I M → Prop} {C : Clause I} {s a : Row I M} {b : Tables I M}

theorem entry_iff : Entry A C s a b ↔ (A a ∧ Agree C s a) ∧ FalseOn C a b := by
  constructor
  · intro h
    exact ⟨h.1, h.2 a h.1.1 h.1.2⟩
  · rintro ⟨⟨ha, hsa⟩, hf⟩
    refine ⟨⟨ha, hsa⟩, ?_⟩
    intro r _ hsr i d h
    rw [← hsr i d h, hsa i d h]
    exact hf i d h

-- Each branch P d keeps only literals of C and the pivot literal falsified by d.
-- Fix one witness t for the common pivot address before considering any input.
-- Even the child representatives q d may differ from t away from P d.
theorem fixed_children {p : I} {P : Bool → Clause I} {t : Row I M}
    (hsub : ∀ d i v, P d i v → C i v ∨ (i = p ∧ v = d))
    (hst : Agree C s t) (q : Bool → Row I M)
    (hq : ∀ d, Agree (P d) (q d) t) :
    ∀ (a : Row I M) (b : Tables I M), Entry A C s a b → a p = t p →
      Entry A (P false) (q false) a b ∨ Entry A (P true) (q true) a b := by
  intro a b he hp
  obtain ⟨⟨ha, hsa⟩, hf⟩ := entry_iff.mp he
  have route (d : Bool) (hd : b p (t p) = d) : Entry A (P d) (q d) a b := by
    refine entry_iff.mpr ⟨⟨ha, ?_⟩, ?_⟩
    · intro i v h
      rw [hq d i v h]
      rcases hsub d i v h with hc | ⟨rfl, rfl⟩
      · exact (hst i v hc).symm.trans (hsa i v hc)
      · exact hp.symm
    · intro i v h
      rcases hsub d i v h with hc | ⟨rfl, rfl⟩
      · exact hf i v hc
      · rw [hp]
        exact hd
  cases e : b p (t p) with
  | false => exact Or.inl (route false e)
  | true => exact Or.inr (route true e)

#print axioms entry_iff
#print axioms fixed_children
end LiftCheck
