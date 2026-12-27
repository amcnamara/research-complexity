import Std

namespace Wiring

variable {C W X : Type}

-- W ranges over active ordinary words only. X includes all the extra vertices.
def Connected {Y : Type} (E : Y → Y → Prop) :=
  ∀ P : Y → Prop, (∀ x y, E x y → (P x ↔ P y)) → ∀ x y, P x ↔ P y

theorem spare : ∀ a b : Fin 3, ∃ c, a ≠ c ∧ b ≠ c := by
  have three : ∀ a b : Fin 3, (a ≠ 0 ∧ b ≠ 0) ∨ (a ≠ 1 ∧ b ≠ 1) ∨
      (a ≠ 2 ∧ b ≠ 2) := by decide
  intro a b
  rcases three a b with h | h | h
  · exact ⟨0, h⟩
  · exact ⟨1, h⟩
  · exact ⟨2, h⟩

structure Groups (C W X : Type) where
  name : C → X
  copy : W → X → Prop
  group : X → Fin 3
  pos : W → W → Prop
  edge : X → X → Prop
  supply : ∀ w g, ∃ x, copy w x ∧ group x = g
  partner : ∀ w, ∃ v, pos w v
  across : ∀ w v x y, copy w x → copy v y → pos w v → group x ≠ group y → edge x y
  all : ∀ x, (∃ c, x = name c ∨ edge x (name c)) ∨ (∃ w, copy w x)

variable (G : Groups C W X)

-- Named pairs have a fixed edge or a common neighbor. Each separately
-- available incidence at an active word may use its own representative.
def Link : C ⊕ W → C ⊕ W → Prop
  | .inl c, .inl d => G.edge (G.name c) (G.name d) ∨
      ∃ x, G.edge x (G.name c) ∧ G.edge x (G.name d)
  | .inl c, .inr w => ∃ x, G.copy w x ∧ G.edge x (G.name c)
  | .inr w, .inl c => ∃ x, G.copy w x ∧ G.edge x (G.name c)
  | .inr w, .inr v => G.pos w v

variable (P : X → Prop) (stable : ∀ x y, G.edge x y → (P x ↔ P y))

include stable in
theorem same {w : W} {x y : X} (hx : G.copy w x) (hy : G.copy w y) : P x ↔ P y := by
  obtain ⟨v, hv⟩ := G.partner w
  obtain ⟨g, gx, gy⟩ := spare (G.group x) (G.group y)
  obtain ⟨z, hz, ez⟩ := G.supply v g
  have a := G.across w v x z hx hz hv (by rwa [ez])
  have b := G.across w v y z hy hz hv (by rwa [ez])
  exact (stable _ _ a).trans (stable _ _ b).symm

def side : C ⊕ W → Prop
  | .inl c => P (G.name c)
  | .inr w => ∃ x, G.copy w x ∧ P x

include stable in
theorem copySide {w : W} {x : X} (hx : G.copy w x) :
    side G P (.inr w) ↔ P x := by
  constructor
  · rintro ⟨y, hy, py⟩
    exact (same G P stable hy hx).mp py
  · exact fun px => ⟨x, hx, px⟩

include stable in
theorem descends (a b : C ⊕ W) (link : Link G a b) :
    side G P a ↔ side G P b := by
  cases a <;> cases b
  · rcases link with e | ⟨x, f, g⟩
    · exact stable _ _ e
    · exact (stable _ _ f).symm.trans (stable _ _ g)
  · obtain ⟨x, hx, e⟩ := link
    exact ((copySide G P stable hx).trans (stable _ _ e)).symm
  · obtain ⟨x, hx, e⟩ := link
    exact (copySide G P stable hx).trans (stable _ _ e)
  · rename_i w v
    obtain ⟨x, hx, ex⟩ := G.supply w 0
    obtain ⟨y, hy, ey⟩ := G.supply v 1
    have e := G.across w v x y hx hy link (by rw [ex, ey]; decide)
    exact ((copySide G P stable hx).trans (stable _ _ e)).trans (copySide G P stable hy).symm

include stable in
theorem represented (x : X) : ∃ a, P x ↔ side G P a := by
  rcases G.all x with ⟨c, eq | e⟩ | ⟨w, hw⟩
  · exact ⟨.inl c, by rw [eq]; exact Iff.rfl⟩
  · exact ⟨.inl c, stable _ _ e⟩
  · exact ⟨.inr w, (copySide G P stable hw).symm⟩

-- Any connected subgraph of these links on the same vertex set suffices.
theorem connected {J : C ⊕ W → C ⊕ W → Prop} (sub : ∀ a b, J a b → Link G a b)
    (con : Connected J) : Connected G.edge := by
  intro T keep x y
  obtain ⟨a, ha⟩ := represented G T keep x
  obtain ⟨b, hb⟩ := represented G T keep y
  have move := con (side G T) (fun i j e => descends G T keep i j (sub i j e)) a b
  exact (ha.trans move).trans hb.symm

#print axioms spare
#print axioms same
#print axioms connected

end Wiring
