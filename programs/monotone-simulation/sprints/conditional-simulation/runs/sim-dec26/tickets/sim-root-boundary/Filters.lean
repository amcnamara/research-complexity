import Std

namespace Filters

/- A word can have several realizations with the same emitted value. -/
theorem projected {X Y : Type} (live : X → Prop) (out : X → Y) (test : Y → Prop)
    (one : Y) (occ : ∃ x, live x ∧ out x = one)
    (uniq : ∀ x, live x → out x = one) :
    (∃ x, live x ∧ test (out x)) ↔ test one := by
  constructor
  · rintro ⟨x, ok, pass⟩
    rwa [uniq x ok] at pass
  · obtain ⟨x, h, eq⟩ := occ
    intro goal
    exact ⟨x, h, by rwa [eq]⟩

/- The good filter is allowed to depend on the negative row and the positive piece. -/
theorem menu {R I J : Type} (pos neg : R → Prop)
    (table : I → J → R → Prop) (piece : I → R → Prop)
    (good : I → J → R → Prop)
    (cover : ∀ r, pos r → ∃ i, piece i r)
    (keep : ∀ i j r, piece i r → table i j r)
    (choose : ∀ i r, neg r → ∃ j, good i j r)
    (drop : ∀ i j r, good i j r → ¬ table i j r) :
    ∀ r, (pos r → ∃ i, ∀ j, table i j r) ∧
         (neg r → ¬ ∃ i, ∀ j, table i j r) := by
  intro r
  constructor
  · intro p
    obtain ⟨i, h⟩ := cover r p
    exact ⟨i, fun j => keep i j r h⟩
  · rintro n ⟨i, all⟩
    obtain ⟨j, g⟩ := choose i r n
    exact drop i j r g (all j)

/- Restriction under an arbitrary input with the low side between V and X. -/
theorem reject {W : Type} (le : W → W → Prop)
    (h : W → Prop) (mono : ∀ u v, le u v → h u → h v)
    (y : W) (no : ¬ h y) : ¬ ∃ x, le x y ∧ h x := by
  rintro ⟨x, sub, yes⟩
  exact no (mono x y sub yes)

theorem disguise {I : Type} (v : Prop) (bits : I → Prop) :
    (∀ a : I → Prop, v ∨ ∃ i, ¬(a i ↔ bits i)) ↔ v := by
  constructor
  · intro all
    rcases all bits with yes | ⟨_, ne⟩
    · exact yes
    · exact False.elim (ne Iff.rfl)
  · intro yes _
    exact Or.inl yes

#print axioms projected
#print axioms menu
#print axioms reject
#print axioms disguise
end Filters
