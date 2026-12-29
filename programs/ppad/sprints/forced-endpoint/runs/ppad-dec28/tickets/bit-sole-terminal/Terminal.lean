import Std

namespace Sole

/- The answer predicate excludes the distinguished source. An arbitrary
   completion of each later coordinate is constrained only on red rows. -/
abbrev Word (I : Type) := Bool × (I → Bool)

theorem redCheck {I : Type} (answer : Word I → Prop) (z : Word I)
    (unique : ∀ v, answer v ↔ v = z) (bits : I → Bool)
    (onRed : z.1 = true → ∀ i, bits i = z.2 i) :
    answer (true, bits) ↔ z.1 = true := by
  rw [unique]
  constructor
  · intro h
    exact (congrArg Prod.fst h).symm
  · intro h
    exact Prod.ext h.symm (funext (onRed h))

variable {V : Type} (s t : V)

def Out (S P : V → V) (v : V) := P (S v) = v
def Inc (S P : V → V) (v : V) := S (P v) = v

/-- The rejected names are paired with all slots other than s. -/
structure Pairing (f g : V → V) : Prop where
  fixed : g s = s
  hole : f t = s
  forward : ∀ u, u ≠ t → f u ≠ s ∧ g (f u) = u
  backward : ∀ v, v ≠ s → g v ≠ t ∧ f (g v) = v

/-- These hypotheses allow both loops and isolates. -/
structure Ends (S P : V → V) : Prop where
  srcOut : Out S P s
  srcNo : ¬Inc S P s
  dstIn : Inc S P t
  dstNo : ¬Out S P t
  other : ∀ v, v ≠ s → v ≠ t → (Out S P v ↔ Inc S P v)

theorem ofPairing (ne : s ≠ t) (f g : V → V) (h : Pairing s t f g) :
    g s = s ∧ f s ≠ s ∧ Ends s t f g := by
  refine ⟨h.fixed, (h.forward s ne).1, (h.forward s ne).2, ?_,
    (h.backward t ne.symm).2, ?_, ?_⟩
  · simpa only [Inc, h.fixed] using (h.forward s ne).1
  · simp only [Out, h.hole, h.fixed, ne, not_false_eq_true]
  · intro v ns nt
    exact iff_of_true (h.forward v nt).2 (h.backward v ns).2

section normalize
variable [DecidableEq V] (S P : V → V)

def send (u : V) : V :=
  if P (S u) = u then S u else if S (P u) = u then s else u

def back (v : V) : V := if S (P v) = v then P v else v

theorem toPairing (h : Ends s t S P) : Pairing s t (send s S P) (back S P) := by
  obtain ⟨so, si, ti, toff, other⟩ := h
  unfold Inc at si ti
  unfold Out at so toff
  refine ⟨by simp [back, si], by simp [send, toff, ti], ?_, ?_⟩
  · intro u nt
    by_cases o : P (S u) = u
    · have i : S (P (S u)) = S u := congrArg S o
      have ns : S u ≠ s := by
        intro e
        rw [e] at i
        exact si i
      simp [send, back, o, ns]
    · have ns : u ≠ s := fun e => o (e.symm ▸ so)
      have i : S (P u) ≠ u := fun he => o ((other u ns nt).mpr he)
      simp [send, back, o, i, ns]
  · intro v ns
    by_cases i : S (P v) = v
    · have o : P (S (P v)) = P v := congrArg P i
      have nt : P v ≠ t := by
        intro e
        rw [e] at o
        exact toff o
      simp [back, send, i, nt]
    · have nt : v ≠ t := fun e => i (e.symm ▸ ti)
      have o : P (S v) ≠ v := fun he => i ((other v ns nt).mp he)
      simp [back, send, i, o, nt]

end normalize

#print axioms redCheck
#print axioms ofPairing
#print axioms toPairing
end Sole
