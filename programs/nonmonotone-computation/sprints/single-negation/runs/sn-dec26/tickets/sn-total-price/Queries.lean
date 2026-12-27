/-! The query circuit (4) on one color and the composition in (3).
The predicates stand for Boolean wires. The graph is arbitrary. -/

namespace TotalPrice

variable {X J B S K : Type}

structure Query (X J : Type) where
  winner : X → Prop
  loser : X → Prop
  bit : X → J → Prop
  edge : X → X → Prop
  witness : ∀ y z, winner y → loser z → ∃ j, bit y j ∧ ¬bit z j
  answer : (X → Prop) → X → Prop
  yes : ∀ A : X → Prop, (∀ y, A y → winner y) → ∀ y, A y → answer A y
  no : ∀ A : X → Prop, (∀ y, A y → winner y) →
    ∀ z, loser z → (∀ y, A y → ¬edge y z) → ¬answer A z

namespace Query

variable (G : Query X J)

def row (A : X → Prop) (x : X) : Prop :=
  G.answer A x ∧ ∀ j, G.bit x j ∨ G.answer (fun y => A y ∧ ¬G.bit y j) x

theorem row_yes (A : X → Prop) (sub : ∀ y, A y → G.winner y)
    (x : X) (hx : A x) : G.row A x := by
  refine ⟨G.yes A sub x hx, fun j => ?_⟩
  by_cases h : G.bit x j
  · exact Or.inl h
  · exact Or.inr (G.yes _ (fun y hy => sub y hy.1) x ⟨hx, h⟩)

theorem row_no (A : X → Prop) (sub : ∀ y, A y → G.winner y)
    (z : X) (hz : G.loser z)
    (unique : ∀ y w, A y → A w → G.edge y z → G.edge w z → y = w) :
    ¬G.row A z := by
  intro h
  by_cases hit : ∃ y, A y ∧ G.edge y z
  · obtain ⟨y, hy, e⟩ := hit
    obtain ⟨j, one, zero⟩ := G.witness y z (sub y hy) hz
    apply G.no (fun w => A w ∧ ¬G.bit w j) (fun w hw => sub w hw.1)
      z hz _ ((h.2 j).resolve_left zero)
    intro w hw he
    have eq := unique y w hy hw.1 e he
    exact hw.2 (eq ▸ one)
  · exact G.no A sub z hz (fun y hy he => hit ⟨y, hy, he⟩) h.1

variable (bin : X → B) (color : B → S → X → K)

def cell (b : B) (s : S) (k : K) (x : X) : Prop :=
  G.winner x ∧ bin x = b ∧ color b s x = k

def assemble (x : X) : Prop :=
  ∃ b, ∀ s, ∃ k, G.row (G.cell bin color b s k) x

theorem accepts (y : X) (hy : G.winner y) :
    G.assemble bin color y := by
  refine ⟨bin y, fun s => ⟨color (bin y) s y, ?_⟩⟩
  exact G.row_yes _ (fun _ h => h.1) y ⟨hy, rfl, rfl⟩

theorem rejects (z : X) (hz : G.loser z)
    (isolates : ∀ b, ∃ s, ∀ y w, G.winner y → G.winner w →
      bin y = b → bin w = b → G.edge y z → G.edge w z →
      color b s y = color b s w → y = w) :
    ¬G.assemble bin color z := by
  rintro ⟨b, hb⟩
  obtain ⟨s, hs⟩ := isolates b
  obtain ⟨k, hk⟩ := hb s
  apply G.row_no (G.cell bin color b s k) (fun _ h => h.1) z hz _ hk
  intro y w hy hw e f
  exact hs y w hy.1 hw.1 hy.2.1 hw.2.1 e f (hy.2.2.trans hw.2.2.symm)

end Query

#print axioms Query.row_yes
#print axioms Query.row_no
#print axioms Query.accepts
#print axioms Query.rejects

end TotalPrice
