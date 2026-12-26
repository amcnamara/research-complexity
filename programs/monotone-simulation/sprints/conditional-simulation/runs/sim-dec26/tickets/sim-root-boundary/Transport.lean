import Std

namespace Transport

variable {D : Type} (le : D → D → Prop) (marked bit old : D → Prop)

def patch (x : D) : Prop :=
  (∃ u, marked u ∧ le u x ∧ bit u) ∨
  (old x ∧ ∀ u, marked u → le x u → bit u)

theorem increasing
    (trans : ∀ x y z, le x y → le y z → le x z)
    (mono : ∀ x y, le x y → old x → old y)
    {x y : D} (xy : le x y) :
    patch le marked bit old x → patch le marked bit old y := by
  rintro (⟨u, m, lo, val⟩ | ⟨v, hi⟩)
  · exact Or.inl ⟨u, m, trans _ _ _ lo xy, val⟩
  · exact Or.inr ⟨mono _ _ xy v, fun u h a => hi u h (trans _ _ _ xy a)⟩

theorem interpolation
    (refl : ∀ x, le x x)
    (compat : ∀ x y, marked x → marked y → le x y → bit x → bit y)
    {x : D} (m : marked x) :
    patch le marked bit old x ↔ bit x := by
  constructor
  · rintro (⟨u, h, lo, v⟩ | ⟨_, hi⟩)
    · exact compat u x h m lo v
    · exact hi x m (refl x)
  · exact fun v => Or.inl ⟨x, m, refl x, v⟩

theorem away {x : D} (sep : ∀ u, marked u → ¬ le u x ∧ ¬ le x u) :
    patch le marked bit old x ↔ old x := by
  constructor
  · rintro (⟨u, h, lo, _⟩ | ⟨v, _⟩)
    · exact ((sep u h).1 lo).elim
    · exact v
  · exact fun v => Or.inr ⟨v, fun u h a => ((sep u h).2 a).elim⟩

/- Patching unary coordinates preserves nesting across successive thresholds. -/
theorem nested (nextBit nextOld : D → Prop)
    (order : ∀ d, nextBit d → bit d) (norm : ∀ d, nextOld d → old d)
    (x : D) : patch le marked nextBit nextOld x → patch le marked bit old x := by
  rintro (⟨u, h, lo, v⟩ | ⟨o, hi⟩)
  · exact Or.inl ⟨u, h, lo, order u v⟩
  · exact Or.inr ⟨norm x o, fun u h a => order u (hi u h a)⟩

/- The remaining proper up-set inequalities after deleting t bottom/top pairs. -/
theorem residual (a b t : Nat) (slack : a + t ≤ b) : a ≤ b - t := by omega

/- Each constrained output recovers the choice of forced ones on the special positions. -/
theorem inject {I R : Type} (special : I → Prop) (pick value : R → I → Prop)
    (sandwich : ∀ r i, special i → (pick r i ↔ value r i))
    (choices : ∀ r s, (∀ i, special i → (pick r i ↔ pick s i)) → r = s)
    (r s : R) (eq : value r = value s) : r = s := by
  apply choices
  intro i hi
  rw [sandwich r i hi, sandwich s i hi, eq]

theorem terminal (m r s l : Nat) (span : s + 1 = r) (ok : l ≤ m) :
    l + (m - l + 1) = m + 1 ∧ l + s + (m - l + 1) = m + r ∧
    l + s + (m - l) = m + s := by omega

#print axioms increasing
#print axioms interpolation
#print axioms away
#print axioms nested
#print axioms residual
#print axioms inject
#print axioms terminal
end Transport
