/- Local implications in raw-patterns.md. No circuit existence axioms. -/
namespace RawPatterns

variable {I : Type} {a b f g p : I → Prop}

def high (p g : I → Prop) : Prop :=
  (∃ i, p i ∧ g i) ∨ ∃ i j, p i ∧ p j ∧ i ≠ j

def seen (p f : I → Prop) : Prop := ∃ i, p i ∧ f i

theorem high_accept
    (V : Prop) (onHigh : ∀ i, g i → f i → a i)
    (old : ∀ i, p i → a i → V)
    (mixed : ∀ i j, p i → p j → i ≠ j → f i → V)
    (target : seen p f) (trigger : high p g) : V := by
  obtain ⟨i, pi, fi⟩ := target
  rcases trigger with ⟨j, pj, gj⟩ | ⟨j, k, pj, pk, jk⟩
  · by_cases eq : i = j
    · subst j
      exact old i pi (onHigh i gj fi)
    exact mixed i j pi pj eq fi
  · by_cases eq : i = j
    · subst j
      exact mixed i k pi pk jk fi
    exact mixed i j pi pj eq fi

theorem low_iff (onLow : ∀ i, ¬g i → (b i ↔ f i))
    (trigger : ¬high p g) : seen p b ↔ seen p f := by
  have compat : ∀ i, p i → (b i ↔ f i) :=
    fun i pi => onLow i (fun gi => trigger (.inl ⟨i,pi,gi⟩))
  constructor
  · rintro ⟨i, pi, bi⟩
    exact ⟨i, pi, (compat i pi).mp bi⟩
  · rintro ⟨i, pi, fi⟩
    exact ⟨i, pi, (compat i pi).mpr fi⟩

theorem gate_identity (V : Prop)
    (onHigh : ∀ i, g i → f i → a i)
    (onLow : ∀ i, ¬g i → (b i ↔ f i))
    (old : ∀ i, p i → a i → V)
    (mixed : ∀ i j, p i → p j → i ≠ j → f i → V) :
    ((high p g ∧ V) ∨ ((high p g ∨ seen p b) ∧ ¬high p g)) ↔
    (seen p f ∨ (high p g ∧ V)) := by
  by_cases h : high p g
  · have force := fun x => high_accept V onHigh old mixed x h
    simp only [h, true_and, true_or, not_true, and_false, or_false]
    exact ⟨Or.inr, fun e => e.elim force id⟩
  · simp only [h, false_and, false_or, not_false_eq_true, and_true, or_false]
    exact low_iff onLow h

theorem edge_validation {X : Type} (below : X → X → Prop)
    (f : X → Prop) (mono : ∀ x y, below x y → f x → f y)
    (x y : X) (fx : f x) : f y ∨ ¬below x y := by
  by_cases le : below x y
  · exact .inl (mono x y le fx)
  exact .inr le

theorem odd_rise (w i : Nat) (accepts : 2*w ≥ 2*i + 1) : i+1 ≤ w := by
  omega

#print axioms gate_identity
#print axioms edge_validation
#print axioms odd_rise
end RawPatterns
