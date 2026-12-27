import Std

namespace PrefixCompress

/- Number a tile's sites 0 through w-1 and its edges 0 through w.
The left and right portions of the exterior lose one site each next
to the first/last cheap edge. Their full blocks then have no cheap
incident edge. Includes the case first = last. -/
theorem exterior {w first last cut : Nat} (cross : Nat → Nat)
    (bracket : ∀ e, e ≤ w → cross e < cut → first ≤ e ∧ e ≤ last)
    (a b : Nat) (bounded : b ≤ w)
    (outside : b < first ∨ last < a) :
    ∀ e, a ≤ e → e ≤ b → cut ≤ cross e := by
  intro e ha hb
  by_cases h : cut ≤ cross e
  · exact h
  have h' := bracket e (by omega) (by omega)
  omega

/- The list of requests in a block can be arbitrarily long.
Each realization starts and finishes on the same unchanged symbols.
Local guesses can be different for different calls. -/
inductive Passages {Tape In Out : Type} (visit : Tape → In → Out → Tape → Prop) :
    Tape → List (In × Out) → Prop
  | nil (t) : Passages visit t []
  | cons {t i o rest} : visit t i o t → Passages visit t rest →
      Passages visit t ((i,o) :: rest)

theorem substitute {Tape In Out : Type} (visit : Tape → In → Out → Tape → Prop)
    (reference donor : Tape)
    (relation : ∀ i o, visit reference i o reference → visit donor i o donor)
    (l : List (In × Out)) (h : Passages visit reference l) :
    Passages visit donor l := by
  induction l with
  | nil => exact .nil _
  | cons p _ ih =>
    cases h with
    | cons step rest => exact .cons (relation _ _ step) (ih rest)

/- Finite version of the end of the record argument. Charge at most
one lost group per good or flagged tile, at most G/4 exceptions
including retained short groups, and at most GH/16 bits in total. -/
theorem commonTiles (G H lost short long good flagged cost : Nat)
    (hH : 0 < H) (partition : G = lost + short + long)
    (ownership : lost ≤ good + flagged)
    (exceptions : 4 * (flagged + short) ≤ G)
    (large : long * H ≤ 4 * cost)
    (budget : 16 * cost ≤ G * H) : G ≤ 4 * good := by
  have cap : (4 * long) * H ≤ G * H := by
    rw [Nat.mul_assoc]
    omega
  have few : 4 * long ≤ G := Nat.le_of_mul_le_mul_right cap hH
  omega

#print axioms exterior
#print axioms substitute
#print axioms commonTiles

end PrefixCompress
