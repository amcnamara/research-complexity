import Std

/-! A gate input is indexed by a set of its actual children.
    The Boolean evaluations use existential activation of local rules. -/
namespace Generation
variable {I : Type}

def holds (rules : (I → Prop) → Prop) (active : I → Prop) :=
  ∃ s, rules s ∧ ∀ i, s i → active i

def alice (p : Prop) (a : I → Prop) (s : I → Prop) :=
  p ∧ ∀ i, a i → s i

def bob (q : Prop) (b : I → Prop) (s : I → Prop) :=
  ¬ q ∨ ∃ i, s i ∧ b i

theorem evalA (p : Prop) (a : I → Prop) : holds (alice p a) a ↔ p := by
  constructor
  · rintro ⟨_, ⟨hp, _⟩, _⟩
    exact hp
  · exact fun hp => ⟨a, ⟨hp, fun _ h => h⟩, fun _ h => h⟩

theorem evalB (q : Prop) (b : I → Prop) : holds (bob q b) (fun i => ¬ b i) ↔ ¬ q := by
  constructor
  · rintro ⟨s, h, hs⟩
    rcases h with h | ⟨i, hi, hb⟩
    · exact h
    · exact (hs i hi hb).elim
  · exact fun h => ⟨fun _ => False, Or.inl h, fun _ f => f.elim⟩

theorem anyCoordinate (p q : Prop) (a b : I → Prop) (s : I → Prop)
    (hx : alice p a s) (hy : ¬ bob q b s) :
    p ∧ q ∧ ∀ i, ¬ (a i ∧ b i) := by
  refine ⟨hx.1, Classical.byContradiction (fun nq => hy (Or.inl nq)), ?_⟩
  exact fun i h => hy (Or.inr ⟨i, hx.2 i h.1, h.2⟩)

theorem anyWitness (x y : (I → Prop) → Prop) (a c : I → Prop) (s : I → Prop)
    (hx : x s ∧ ∀ i, s i → a i) (hy : ¬ holds y c)
    (legal : ∀ i, ¬ (a i ∧ ¬ c i)) : x s ∧ ¬ y s := by
  refine ⟨hx.1, fun h => hy ⟨s, h, ?_⟩⟩
  exact fun i hi => Classical.byContradiction fun hc => legal i ⟨hx.2 i hi, hc⟩

#print axioms evalA
#print axioms evalB
#print axioms anyCoordinate
#print axioms anyWitness
end Generation
