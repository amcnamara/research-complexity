import Std

/-! The local obstruction in criterion.md. Inputs are sets of true
indices. The word, address and availability of the addressed helper are
separate. The third alternative may omit the primary at that address. -/
namespace Conflict

variable {I : Type}
abbrev Bits (I : Type) := I → Prop

structure Bank (I : Type) where
  easy : Bits I → Prop
  word : Bits I → Prop
  addr : Bits I → I
  unique : ∀ U M N i j, ¬ easy U → word M → word N →
    (∀ k, M k → k ≠ i → U k) →
    (∀ k, N k → k ≠ j → U k) → M = N

variable (b : Bank I)

def gate (U Y : Bits I) (loan : Bits I → Prop) : Prop :=
  b.easy U ∨ ∃ M, b.word M ∧
    (∀ k, M k → k ≠ b.addr M → U k) ∧
    (M (b.addr M) →
       (U (b.addr M) ∧ Y (b.addr M)) ∨
       (U (b.addr M) ∧ loan M) ∨
       (Y (b.addr M) ∧ loan M))

/-- No restriction on which other loans are high. -/
theorem pivot (M U Y : Bits I) (loan : Bits I → Prop)
    (no : ¬ b.easy U) (ok : b.word M)
    (main : ∀ k, M k → k ≠ b.addr M → U k)
    (hit : M (b.addr M)) (one : U (b.addr M) ↔ ¬ Y (b.addr M)) :
    gate b U Y loan ↔ loan M := by
  constructor
  · rintro (easy | ⟨N,valid,rest,h⟩)
    · exact False.elim (no easy)
    have eq := b.unique U M N (b.addr M) (b.addr N) no ok valid main rest
    subst N
    rcases h hit with ⟨p,y⟩ | ⟨_,l⟩ | ⟨_,l⟩
    · exact False.elim (one.mp p y)
    · exact l
    · exact l
  · intro h
    refine Or.inr ⟨M,ok,main,fun _ => Or.inr ?_⟩
    by_cases y : Y (b.addr M)
    · exact Or.inr ⟨y,h⟩
    · exact Or.inl ⟨one.mpr y,h⟩

variable {L G : Type}

def union (X Y : Bits L) : Bits L := fun l => X l ∨ Y l

/-- A disjoint OR, with labels assigned to groups and each group
tested only on its own projection. Irrelevant labels may be assigned
arbitrarily. -/
def split (f : Bits L → Prop) (owner : L → G) :=
  ∃ g : G → Bits L → Prop, ∀ Z, f Z ↔ ∃ i, g i (fun l => owner l = i ∧ Z l)

theorem cross (f : Bits L → Prop) (owner : L → G) (X Y : Bits L)
    (a b : G) (ne : a ≠ b)
    (left : ∀ i, X i → owner i = a) (right : ∀ i, Y i → owner i = b)
    (fx : ¬ f X) (fy : ¬ f Y) (win : f (union X Y)) : ¬ split f owner := by
  rintro ⟨g,e⟩
  obtain ⟨i,h⟩ := (e _).mp win
  by_cases ib : i = b
  · apply fy
    refine (e _).mpr ⟨i,?_⟩
    have eq : (fun l => owner l = i ∧ union X Y l) =
        (fun l => owner l = i ∧ Y l) := by
      funext l
      apply propext
      constructor
      · rintro ⟨hi,hx|hy⟩
        · exact False.elim (ne ((left l hx).symm.trans (hi.trans ib)))
        · exact ⟨hi,hy⟩
      · exact fun k => ⟨k.1,Or.inr k.2⟩
    exact eq ▸ h
  · apply fx
    refine (e _).mpr ⟨i,?_⟩
    have eq : (fun l => owner l = i ∧ union X Y l) =
        (fun l => owner l = i ∧ X l) := by
      funext l
      apply propext
      constructor
      · rintro ⟨hi,hx|hy⟩
        · exact ⟨hi,hx⟩
        · exact False.elim (ib (hi.symm.trans (right l hy)))
      · exact fun k => ⟨k.1,Or.inl k.2⟩
    exact eq ▸ h

#print axioms pivot
#print axioms cross
end Conflict
