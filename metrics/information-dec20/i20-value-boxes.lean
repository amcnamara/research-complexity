import Std

namespace ValueBoxes

/-- Joining compatible coordinate choices. Even conflicting pins
on a shared axis cause no obstruction because we take the first
pin on that axis. Membership here means coordinatewise membership
before trimming the full box. -/
theorem joinPins {I L : Type} (C D : I → Prop) [DecidablePred C]
    (allowed : I → L → Prop) (p q : I → L)
    (left : ∀ i, C i → allowed i (p i))
    (right : ∀ i, D i → allowed i (q i)) :
    ∀ i, C i ∨ D i → allowed i (if C i then p i else q i) := by
  intro i h
  by_cases c : C i
  · simp only [if_pos c]
    exact left i c
  · simp only [if_neg c]
    exact right i (h.resolve_left c)

/-- Count surviving extensions across a family of equally weighted
posterior atoms after clearing denominators. -/
theorem extensionAverage (xs : List Nat) (cap : Nat)
    (bound : ∀ a ∈ xs, a ≤ cap) :
    xs.sum ≤ cap * xs.length := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    have top := bound x (by simp)
    have tail := ih (fun a ha => bound a (by simp [ha]))
    simp only [List.sum_cons, List.length_cons, Nat.mul_add, Nat.mul_one]
    omega

/-- Coordinate retention charges in logarithmic units. -/
theorem twoHits (total ignored shared budget : Nat)
    (skip : ignored ≤ 8*budget) (refund : shared ≤ 6*budget) :
    2*total ≤ 2*(total-ignored)-shared + 22*budget := by omega

#print axioms joinPins
#print axioms extensionAverage
#print axioms twoHits
end ValueBoxes
