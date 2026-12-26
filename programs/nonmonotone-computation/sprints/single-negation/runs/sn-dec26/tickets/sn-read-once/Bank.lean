import Std

/-! Per-label marker supply and guard calculation for (15)-(18).
Each label is unallocated or assigned to a single conflict. -/

namespace ReadOnce.Bank

variable {V E I : Type}

def star (inc : E → V → Prop) (charge : I → Option E) (o d : V → Prop) (a : I → Prop) :=
  (∀ i, charge i = none → a i) ∧
    ∀ v, o v ∨ (d v ∧ ∀ e, inc e v → ∀ i, charge i = some e → a i)

theorem noConflict (inc : E → V → Prop) (charge : I → Option E)
    (o d : V → Prop) (a : I → Prop)
    (clean : ∀ e, ∃ v, inc e v ∧ ¬o v) :
    star inc charge o d a ↔ (∀ v, o v ∨ d v) ∧ ∀ i, a i := by
  constructor
  · rintro ⟨free, use⟩
    constructor
    · intro v
      exact (use v).imp_right And.left
    · intro i
      cases h : charge i with
      | none => exact free i h
      | some e =>
        obtain ⟨v, atV, zero⟩ := clean e
        exact ((use v).resolve_left zero).2 e atV i h
  · rintro ⟨occ, full⟩
    exact ⟨fun i _ => full i, fun v => (occ v).imp_right
      (fun hv => ⟨hv, fun _ _ i _ => full i⟩)⟩

theorem cofactor (t pm ps q h ha : Prop) [Decidable q] (mono : h → ha) (eq : ¬q → (ps ↔ pm)) :
    (t ∧ ((ps ∧ h) ∨ (q ∧ ha))) ↔
      (t ∧ (pm ∨ q) ∧ (if q then ha else h)) := by
  by_cases hq : q
  · simp only [if_pos hq, hq, true_and, or_true]
    exact and_congr_right fun _ => ⟨fun a => a.elim (fun x => mono x.2) id, Or.inr⟩
  · simp [hq, eq hq]

def fresh (fee : I → Option E) (hit : E → Prop) (i : I) : Prop :=
  ∀ e, fee i = some e → ¬hit e

-- The markers supplied in a proof choosing exactly one port per vertex.
theorem placement (inc : E → V → Prop) (fee : I → Option E) (o : V → Prop) (i : I) :
    (fee i = none ∨ ∃ e, fee i = some e ∧ ∃ v, inc e v ∧ ¬o v) ↔
      fresh fee (fun e => ∀ v, inc e v → o v) i := by
  constructor
  · rintro (empty | ⟨e, he, v, hv, no⟩) f hf bad
    · rw [empty] at hf
      contradiction
    · have h := Option.some.inj (he.symm.trans hf)
      subst f
      exact no (bad v hv)
  · intro h
    cases he : fee i with
    | none => exact .inl rfl
    | some e =>
      refine .inr ⟨e, rfl, ?_⟩
      apply Classical.byContradiction
      intro nh
      exact h e he fun v hv => Classical.byContradiction fun hn => nh ⟨v, hv, hn⟩

theorem pass (fee : I → Option E) (hit paid : E → Prop)
    (valid : ∀ i e, fee i = some e → paid e)
    (G : (I → Prop) → Prop) (Y : I → Prop)
    (mono : ∀ u v : I → Prop, (∀ i, u i → v i) → G u → G v)
    (top : G (fun _ => True))
    (safe : ∀ e, paid e → ¬G Y → ¬G (fun i => Y i ∨ fee i ≠ some e)) :
    ¬G (fun i => Y i ∨ ((∃ e, hit e) ∧ fresh fee hit i)) ↔
      ¬G Y ∧ ((¬∃ e, hit e ∧ ¬paid e) ∨ ∃ e, hit e ∧ paid e) := by
  constructor
  · intro low
    refine ⟨fun h => low (mono Y _ (fun _ hi => .inl hi) h), ?_⟩
    by_cases has : ∃ e, hit e ∧ paid e
    · exact .inr has
    · left
      rintro ⟨e, conflict, _⟩
      apply low
      apply mono _ _ _ top
      intro i _
      exact .inr ⟨⟨e, conflict⟩, fun f hf bad => has ⟨f, bad, valid i f hf⟩⟩
  · rintro ⟨old, noOrHit⟩ high
    by_cases has : ∃ e, hit e ∧ paid e
    · obtain ⟨e, bad, hx⟩ := has
      apply safe e hx old
      refine mono _ _ ?_ high
      rintro i (y | ⟨_, freshAt⟩)
      · exact .inl y
      · exact .inr fun h => freshAt e h bad
    · apply old
      refine mono _ _ ?_ high
      rintro i (y | ⟨⟨e, bad⟩, _⟩)
      · exact y
      · exact False.elim ((noOrHit.resolve_right has)
          ⟨e, bad, fun hx => has ⟨e, bad, hx⟩⟩)

#print axioms noConflict
#print axioms cofactor
#print axioms placement
#print axioms pass

end ReadOnce.Bank
