import Std

/-!
Core implications of lift.md. Predicates stand for bits. The proof is
independent of how many times a label occurs in a proof. The finite graph
construction, circuit sizes, balancing argument and measure estimate are on paper.
-/

namespace Lift

variable {X Z I V : Type}

-- All occurrences of the NOT read a single signal. P and Q can both hold.
theorem share (P Q g h : Prop) (C D : Prop → Prop) :
    let z := ¬((P ∧ g) ∨ (Q ∧ h))
    ((P ∧ Q) ∨ (P ∧ C z) ∨ (Q ∧ D z)) ↔
      ((P ∧ Q) ∨ (P ∧ C (¬g)) ∨ (Q ∧ D (¬h))) := by
  by_cases hp : P <;> by_cases hq : Q <;> simp [hp, hq]

-- The only colored edges inside the chosen vertices are the intended pairs.
def decode (edge : I → V → V → Prop) (on : V → Prop) (i : I) : Prop :=
  ∃ u v, edge i u v ∧ on u ∧ on v

theorem projectPairs (edge : I → V → V → Prop)
    (left right : I → V) (chosen : V → Prop)
    (existsPair : ∀ i, edge i (left i) (right i))
    (induced : ∀ i u v, edge i u v → chosen u → chosen v →
      (u = left i ∧ v = right i) ∨ (u = right i ∧ v = left i))
    (x : I → Prop) (on : V → Prop)
    (sub : ∀ u, on u → chosen u)
    (l : ∀ i, on (left i) ↔ x i)
    (r : ∀ i, on (right i) ↔ x i) :
    decode edge on = x := by
  funext i
  apply propext
  constructor
  · rintro ⟨u, v, e, hu, hv⟩
    rcases induced i u v e (sub u hu) (sub v hv) with h | h
    · exact (l i).mp (h.1 ▸ hu)
    · exact (r i).mp (h.1 ▸ hu)
  · intro h
    exact ⟨left i, right i, existsPair i, (l i).mpr h, (r i).mpr h⟩

-- Arbitrary replacement guard and positive cofactors. A low conflict support
-- upper-bounds an entire projection of f, so the D cofactor works there.
theorem conflict (le : Z → Z → Prop) (F G D : Z → Prop)
    (positive : ∀ a b, le a b → G a → G b)
    (low : ∀ z, ¬G z → (D z ↔ F z))
    (f : X → Prop) (proj : X → Z) (atProj : ∀ x, F (proj x) ↔ f x)
    (s : Z) (inside : ∀ x, le (proj x) s) (accepted : ¬G s) :
    ∀ x, D (proj x) ↔ f x :=
  fun x => (low _ (fun h => accepted (positive _ _ (inside x) h))).trans (atProj x)

-- Unless A already works on an independent orientation, the producer
-- must accept a low witness there. Its support is also low and true.
theorem orientation (le : Z → Z → Prop) (F G A D : Z → Prop)
    (positive : ∀ a b, le a b → G a → G b)
    (low : ∀ z, ¬G z → (D z ↔ F z))
    (high : ∀ z, G z → (A z ↔ F z)) (below : ∀ z, A z → F z)
    (f : X → Prop) (proj : X → Z) (atProj : ∀ x, F (proj x) ↔ f x)
    (miss : ¬∀ x, A (proj x) ↔ f x)
    (proof : Z → Prop)
    (cover : ∀ z, D z → ∃ s, proof s ∧ le s z ∧ D s) :
    ∃ x s, proof s ∧ le s (proj x) ∧ ¬G s ∧ F s := by
  apply Classical.byContradiction
  intro no
  apply miss
  intro x
  refine ⟨fun a => (atProj x).mp (below _ a), ?_⟩
  intro hx
  have fx := (atProj x).mpr hx
  by_cases h : G (proj x)
  · exact (high _ h).mpr fx
  obtain ⟨s, hs, hle, hd⟩ := cover _ ((low _ h).mpr fx)
  have hg : ¬G s := fun g => h (positive _ _ hle g)
  exact False.elim (no ⟨x, s, hs, hle, hg, (low _ hg).mp hd⟩)

-- Cut argument used after every splice has been shown conflict-free.
-- L and R are the chosen member's two sets, U and W the two unions.
def dom (E : V → V → Prop) (S : V → Prop) (v : V) : Prop :=
  S v ∨ ∃ u, S u ∧ E u v

theorem coverCut (E : V → V → Prop) (symm : ∀ u v, E u v → E v u)
    (L R U W : V → Prop) (lu : ∀ v, L v → U v) (rw : ∀ v, R v → W v)
    (dominates : ∀ v, dom E L v ∨ dom E R v)
    (noCross : ∀ u v, U u → W v → E u v → False)
    (a b : V) (ha : dom E L a) (hb : ¬dom E L b) (edge : E a b) :
    ¬(U a ∨ W a) ∨ ¬(U b ∨ W b) := by
  have wa : ¬W a := by
    intro hw
    rcases ha with l | ⟨u, l, e⟩
    · exact hb (.inr ⟨a, l, edge⟩)
    · exact noCross u a (lu u l) hw e
  by_cases u : U a
  · right
    intro atB
    have wb : ¬W b := fun w => noCross a b u w edge
    have ub := atB.resolve_right wb
    rcases (dominates b).resolve_left hb with r | ⟨v, r, e⟩
    · exact wb (rw b r)
    · exact noCross b v ub (rw v r) (symm v b e)
  · exact .inl (fun h => wa (h.resolve_left u))

#print axioms share
#print axioms projectPairs
#print axioms conflict
#print axioms orientation
#print axioms coverCut

end Lift
