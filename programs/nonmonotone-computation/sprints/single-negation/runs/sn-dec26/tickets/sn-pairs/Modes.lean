import Std

/-! Logical facts used in the one-pair construction in modes.md.
The graphical cut, table counts and circuit accounting are hand arguments. -/

namespace TaggedPair

abbrev Word (I : Type) := I → Prop
variable {I : Type}

def route (x a : Word I) (b : Prop) : Word I := fun i => x i ∨ b ∧ a i
def gate (x a : Word I) (b c : Prop) : Word I :=
  fun i => (b ∧ x i) ∨ (c ∧ (x i ∨ a i))

theorem data (x a : Word I) (b c : Prop) (live : b ∨ c) :
    gate x a b c = route x a c := by
  funext i
  apply propext
  constructor
  · rintro (⟨_, h⟩ | ⟨hc, h | h⟩)
    · exact .inl h
    · exact .inl h
    · exact .inr ⟨hc, h⟩
  · rintro (h | ⟨hc, h⟩)
    · exact live.elim (fun hb => .inl ⟨hb, h⟩) (fun hc => .inr ⟨hc, .inl h⟩)
    · exact .inr ⟨hc, .inr h⟩

-- A pure first-mode proof never supplies the second selector input.
theorem first (x a : Word I) : route x a False = x := by
  funext i
  simp [route]

-- A pure second-mode proof supplies precisely its old labels through x or a.
theorem second (x a s : Word I) (recover : ∀ i, x i ∨ a i ↔ s i) :
    route x a True = s := by
  funext i
  simp [route, recover i]

theorem mixed (G : Word I → Prop) (high : G (fun _ => True)) (x a : Word I)
    (all : ∀ i, a i) : G (route x a True) := by
  have e : route x a True = (fun _ => True) := by
    funext i
    simp [route, all i]
  rw [e]
  exact high

theorem tied (f : Word I → Prop) (x a : Word I) (p m q t : Prop) :
    ((p ∧ m ∧ t ∨ q ∧ t) ∧ f (route x a (q ∧ t))) ↔
    t ∧ (p ∧ m ∨ q) ∧ f (route x a q) := by
  by_cases h : t <;> simp [h]

-- A low complete proof implies the label. Raising just this label cannot
-- make a high proof low. Agreement is only needed if it was present.
theorem mandatory (g g' label : Prop) (mono : g → g') (need : ¬g → label)
    (agree : label → g' → g) : ¬g' ↔ ¬g :=
  ⟨fun h k => h (mono k), fun h k => h (agree (need h) k)⟩

-- A box in an old query lifts to two boxes for a context with no exterior
-- proof, and just one for a specified mode. "none" marks a mixed proof.
theorem boxes {P Q J : Type} (K : P → Q → Prop)
    (L : J → P → Prop) (R : J → Q → Prop)
    (cover : ∀ p q, K p q ↔ ∃ j, L j p ∧ R j q)
    (p : P) (q : Q) (i k : Option Bool) (allow : Bool → Prop) :
    ((∃ b, allow b ∧ i = some b ∧ k = some b) ∧ K p q) ↔
      ∃ b j, allow b ∧ (i = some b ∧ L j p) ∧ (k = some b ∧ R j q) := by
  constructor
  · rintro ⟨⟨b, hb, hi, hk⟩, he⟩
    obtain ⟨j, hl, hr⟩ := (cover p q).mp he
    exact ⟨b, j, hb, ⟨hi, hl⟩, hk, hr⟩
  · rintro ⟨b, j, hb, ⟨hi, hl⟩, hk, hr⟩
    exact ⟨⟨b, hb, hi, hk⟩, (cover p q).mpr ⟨j, hl, hr⟩⟩

-- An old prime needed in a column with an exterior can itself be realized
-- with an exterior. A column with no exterior is largest, if it exists.
theorem sibling {A : Type} (Ext : (A → Prop) → Prop) (C D : A → Prop)
    (real : Ext C ∨ ∀ x, D x → C x)
    (le : ∀ x, C x → D x) (hd : Ext D) : Ext C := by
  rcases real with h | h
  · exact h
  · have e : C = D := funext fun x => propext ⟨le x, h x⟩
    rw [e]
    exact hd

#print axioms data
#print axioms first
#print axioms second
#print axioms mixed
#print axioms tied
#print axioms mandatory
#print axioms boxes
#print axioms sibling

end TaggedPair
