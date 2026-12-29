import Std

/- A rule fixes one symbol per observation. Its witness may depend on both
   the observation and the instance. No finiteness is needed for the duality. -/
namespace Joint
variable {I U V A : Type} (E : I → U → Prop)

def Legal (f : U → A) (i : I) (a : A) : Prop :=
  ∃ x, E i x ∧ f x = a

def Rule (A : Type) : Prop :=
  ∃ R : (U → A) → A, ∀ f i, Legal E f i (R f)

def Meet (A : Type) : Prop :=
  ∀ z : A → I, ∃ x, ∀ a, E (z a) x

private theorem counter {X : Type} (P : X → Prop) (h : ¬ ∀ x, P x) :
    ∃ x, ¬P x := by
  apply Classical.byContradiction
  intro bad
  exact h fun x => Classical.byContradiction fun no => bad ⟨x, no⟩

theorem rule_iff : Rule E A ↔ Meet E A := by
  constructor
  · rintro ⟨R, good⟩ z
    apply Classical.byContradiction
    intro bad
    have miss (x : U) := counter (fun a => E (z a) x) (fun h => bad ⟨x,h⟩)
    let f := fun x => Classical.choose (miss x)
    obtain ⟨x, hx, eq⟩ := good f (z (R f))
    have no : ¬E (z (f x)) x := Classical.choose_spec (miss x)
    rw [eq] at no
    exact no hx
  · intro meet
    have existsReply (f : U → A) : ∃ a, ∀ i, Legal E f i a := by
      apply Classical.byContradiction
      intro bad
      have miss (a : A) := counter (fun i => Legal E f i a) (fun h => bad ⟨a,h⟩)
      obtain ⟨x, hx⟩ := meet (fun a => Classical.choose (miss a))
      exact Classical.choose_spec (miss (f x)) ⟨x, hx (f x), rfl⟩
    exact ⟨fun f => Classical.choose (existsReply f),
           fun f => Classical.choose_spec (existsReply f)⟩

def Project (p : U → V) (i : I) (y : V) := ∃ x, E i x ∧ p x = y

theorem project_iff (p : U → V) :
    Rule (Project E p) A ↔ ∀ z : A → I, ∃ y, ∀ a, ∃ x, E (z a) x ∧ p x = y :=
  rule_iff (Project E p)

/-- If any tuple with one duplicate has a witness, then a question with no
    common symbol misses at most one symbol on any given instance. -/
theorem at_most_one_missing
    (meet : ∀ z : A → I, (∃ a b, a ≠ b ∧ z a = z b) → ∃ x, ∀ a, E (z a) x)
    (f : U → A) (no : ¬ ∃ a, ∀ i, Legal E f i a)
    (i : I) (a b : A) (ha : ¬ Legal E f i a) (hb : ¬ Legal E f i b) :
    a = b := by
  classical
  apply Classical.byContradiction
  intro h
  have miss (c : A) := counter (fun j => Legal E f j c) (fun g => no ⟨c,g⟩)
  let z (c : A) := if c = a ∨ c = b then i else Classical.choose (miss c)
  have avoid (c : A) : ¬Legal E f (z c) c := by
    unfold z
    split
    · rename_i e
      rcases e with rfl | rfl
      · exact ha
      · exact hb
    · exact Classical.choose_spec (miss c)
  obtain ⟨x,hx⟩ := meet z ⟨a, b, h, by simp [z]⟩
  exact avoid (f x) ⟨x, hx (f x), rfl⟩

#print axioms rule_iff
#print axioms project_iff
#print axioms at_most_one_missing
end Joint
