import Std

/- The atomic diagram at (x,y) records all atomic facts, including
   directions, loops and equality. An atom may test any such fact.
   Quantifying overwrites just one coordinate. -/
namespace TwoNames

inductive F (P : Type) where
  | atom (test : P → Prop)
  | neg (p : F P)
  | conj (p q : F P)
  | exX (p : F P)
  | exY (p : F P)

variable {P A C : Type} (D D' : A → A → P) (c : A → C)

def sat : F P → A → A → Prop
  | .atom test, x, y => test (D x y)
  | .neg p, x, y => ¬ sat p x y
  | .conj p q, x, y => sat p x y ∧ sat q x y
  | .exX p, _, y => ∃ x, sat p x y
  | .exY p, x, _ => ∃ y, sat p x y

/-- Store, on the original structure only, one truth bit at each
    vertex per quantified subformula occurrence. -/
def records : F P → Prop
  | .atom _ => True
  | .neg p => records p
  | .conj p q => records p ∧ records q
  | .exX p => records p ∧
      ∀ x y, c x = c y → (sat D (.exX p) x x ↔ sat D (.exX p) y y)
  | .exY p => records p ∧
      ∀ x y, c x = c y → (sat D (.exY p) x x ↔ sat D (.exY p) y y)

/-- The same vertex sees exactly the same set of (color, diagram)
    pairs before and after the change, with either coordinate fixed. -/
structure Cover : Prop where
  fixY : ∀ x y, ∃ z, c x = c z ∧ D x y = D' z y
  fixX : ∀ x y, ∃ z, c y = c z ∧ D x y = D' x z

theorem preserve (go : Cover D D' c) (back : Cover D' D c)
    (p : F P) (h : records D c p) (x y u v : A)
    (hx : c x = c u) (hy : c y = c v) (hd : D x y = D' u v) :
    sat D p x y ↔ sat D' p u v := by
  induction p generalizing x y u v with
  | atom test => simp only [sat, hd]
  | neg p ih => exact not_congr (ih h x y u v hx hy hd)
  | conj p q ip iq =>
    exact and_congr (ip h.1 x y u v hx hy hd) (iq h.2 x y u v hx hy hd)
  | exX p ih =>
    refine (h.2 y v hy).trans ?_
    simp only [sat]
    constructor
    · rintro ⟨a, ha⟩
      obtain ⟨b, hb, hD⟩ := go.fixY a v
      exact ⟨b, (ih h.1 a v b v hb rfl hD).mp ha⟩
    · rintro ⟨b, hb⟩
      obtain ⟨a, ha, hD⟩ := back.fixY b v
      exact ⟨a, (ih h.1 a v b v ha.symm rfl hD.symm).mpr hb⟩
  | exY p ih =>
    refine (h.2 x u hx).trans ?_
    simp only [sat]
    constructor
    · rintro ⟨a, ha⟩
      obtain ⟨b, hb, hD⟩ := go.fixX u a
      exact ⟨b, (ih h.1 u a u b rfl hb hD).mp ha⟩
    · rintro ⟨b, hb⟩
      obtain ⟨a, ha, hD⟩ := back.fixX u b
      exact ⟨a, (ih h.1 u a u b rfl ha.symm hD.symm).mpr hb⟩

/-- To obtain one direction of cover it suffices to supply a
    replacement for each endpoint of the changed pair. -/
theorem cover_pair (rev : P → P)
    (flip : ∀ x y, D y x = rev (D x y))
    (flip' : ∀ x y, D' y x = rev (D' x y))
    (a b : A)
    (fixed : ∀ x y, ¬ (x = a ∧ y = b) → ¬ (x = b ∧ y = a) → D x y = D' x y)
    (keepA : ∃ z, c b = c z ∧ D a b = D' a z)
    (keepB : ∃ z, c a = c z ∧ D a b = D' z b) :
    Cover D D' c := by
  obtain ⟨r, hr, pr⟩ := keepA
  obtain ⟨s, hs, ps⟩ := keepB
  have left (x y : A) : ∃ z, c y = c z ∧ D x y = D' x z := by
    by_cases f : x = a ∧ y = b
    · obtain ⟨rfl, rfl⟩ := f
      exact ⟨r, hr, pr⟩
    by_cases g : x = b ∧ y = a
    · obtain ⟨rfl, rfl⟩ := g
      exact ⟨s, hs, by rw [flip y x, flip' s x, ps]⟩
    exact ⟨y, rfl, fixed x y f g⟩
  refine ⟨?_, left⟩
  intro x y
  obtain ⟨z, hz, hD⟩ := left y x
  exact ⟨z, hz, by rw [flip y x, flip' y z, hD]⟩

#print axioms preserve
#print axioms cover_pair
end TwoNames
