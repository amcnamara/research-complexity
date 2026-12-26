import Std

namespace BandPins

abbrev Word (A : Type) := A → Prop

variable {A : Type}

def Sub (u v : Word A) := ∀ j, u j → v j

def pin (P S : Word A) : Word A := fun j => P j ∨ S j
def remain (N S : Word A) : Word A := fun j => N j ∧ ¬ S j

/-- Pinning to one preserves the accepting completion at the new maximum.
    No regularity is assumed of the lifted call beyond its positive behavior. -/
theorem yes (f : Word A → Prop) (mono : ∀ x y, Sub x y → f x → f y)
    (C : Word A → Word A → Prop)
    (exactCall : ∀ y, C y (fun j => ¬ y j) ↔ f y)
    (positive : ∀ y z n, Sub z n → C y z → C y n)
    (P N S : Word A) (complete : ∀ j, P j ∨ N j) (ok : f P) :
    C (pin P S) (remain N S) := by
  have up : f (pin P S) := mono P _ (fun _ h => Or.inl h) ok
  refine positive _ _ _ ?_ ((exactCall _).mpr up)
  intro j h
  exact ⟨(complete j).resolve_left (fun hp => h (.inl hp)), fun hs => h (.inr hs)⟩

/-- Cover every clash and preserve a no at the enlarged word. -/
theorem no (f : Word A → Prop) (C : Word A → Word A → Prop)
    (exactCall : ∀ y, C y (fun j => ¬ y j) ↔ f y)
    (P N S : Word A) (complete : ∀ j, P j ∨ N j)
    (covers : ∀ j, P j → N j → S j)
    (off : ¬ f (pin P S)) : ¬ C (pin P S) (remain N S) := by
  have eq : remain N S = fun j => ¬ pin P S j := by
    funext j
    apply propext
    constructor
    · rintro ⟨hn, ns⟩ (hp|hs)
      · exact ns (covers j hp hn)
      · exact ns hs
    · intro h
      exact ⟨(complete j).resolve_left (fun hp => h (.inl hp)), fun hs => h (.inr hs)⟩
  rw [eq, exactCall]
  exact off

/-- Per-slot code. At the upper input a missing chosen edge must have
    been deleted. Disagreements only occur at missing positions. -/
theorem decode (missing deleted diff : Prop)
    (absent : missing → deleted) (disagree : diff → missing) :
    (diff ∨ (deleted ∧ ¬ missing) → deleted) ∧
    ((diff ∨ (deleted ∧ ¬ missing)) ∨ missing ↔ deleted) := by
  constructor
  · rintro (h | ⟨h, _⟩)
    · exact absent (disagree h)
    · exact h
  · constructor
    · rintro ((h | ⟨h, _⟩) | h)
      · exact absent (disagree h)
      · exact h
      · exact absent h
    · intro h
      by_cases m : missing
      · exact .inr m
      · exact .inl (.inr ⟨h, m⟩)

#print axioms yes
#print axioms no
#print axioms decode

end BandPins
