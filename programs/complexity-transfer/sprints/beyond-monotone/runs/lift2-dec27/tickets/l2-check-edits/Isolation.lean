/- Local implications in the independent edit review. Std only. -/
import Std

namespace EditCheck
variable {V : Type}

/-- Each live neighbor admits one of two ports. Compatibility of every pair
    with a common port forces one port to work for all neighbors at once.
    The diagonal is included. A single available port can be repeated. -/
theorem pairExtension (admits : V → Bool → Prop)
    (pair : ∀ i j, ∃ p, admits i p ∧ admits j p) :
    ∃ p, ∀ i, admits i p := by
  classical
  by_cases h : ∀ i, admits i false
  · exact ⟨false, h⟩
  · obtain ⟨i, hi⟩ := Classical.not_forall.mp h
    refine ⟨true, fun j => ?_⟩
    obtain ⟨p, h₁, h₂⟩ := pair i j
    cases p
    · exact (hi h₁).elim
    · exact h₂

/-- Reflexive reachability in at most n directed steps. -/
def yes (onEdge : V → V → Prop) (target : V) : Nat → V → Prop
  | 0, u => u = target
  | n + 1, u => u = target ∨ ∃ w, onEdge u w ∧ yes onEdge target n w

/-- The independent negative rail uses an explicit input for absent edges. -/
def no (offEdge : V → V → Prop) (target : V) : Nat → V → Prop
  | 0, u => u ≠ target
  | n + 1, u => u ≠ target ∧ ∀ w, offEdge u w ∨ no offEdge target n w

/-- On a closed set, inconsistent rails elsewhere cannot leak into the answer.
    The target can be anywhere. -/
theorem isolate (S : V → Prop) (E F : V → V → Prop)
    (exactHere : ∀ u, S u → ∀ w, F u w ↔ ¬ E u w)
    (closed : ∀ u, S u → ∀ w, E u w → S w)
    (t : V) (n : Nat) (u : V) (hu : S u) :
    (yes E t n u → S t) ∧ (no F t n u ↔ ¬ yes E t n u) := by
  classical
  induction n generalizing u with
  | zero =>
    simp only [no, yes, ne_eq]
    exact ⟨fun h => h ▸ hu, trivial⟩
  | succ n ih =>
    simp only [no, yes]
    constructor
    · rintro (h | ⟨w, hw, hr⟩)
      · exact h ▸ hu
      · exact (ih w (closed u hu w hw)).1 hr
    · constructor
      · rintro ⟨hne, h⟩ (heq | ⟨w, hw, hr⟩)
        · exact hne heq
        · rcases h w with hf | hn
          · exact (exactHere u hu w).mp hf hw
          · exact (ih w (closed u hu w hw)).2.mp hn hr
      · intro h
        refine ⟨fun heq => h (.inl heq), fun w => ?_⟩
        by_cases hw : E u w
        · exact .inr ((ih w (closed u hu w hw)).2.mpr
            (fun hr => h (.inr ⟨w, hw, hr⟩)))
        · exact .inl ((exactHere u hu w).mpr hw)

#print axioms pairExtension
#print axioms isolate
end EditCheck
