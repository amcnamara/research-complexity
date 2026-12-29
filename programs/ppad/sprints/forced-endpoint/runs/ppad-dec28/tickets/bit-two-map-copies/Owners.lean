import Std

namespace Lane
/- The owner number increases exactly at a hit. Number 0 denotes
   the block entrance, later numbers are successive old hit edges. -/
def owners (p : Nat) : List Bool → List Nat
  | [] => [p]
  | x :: xs => p :: owners (if x then p+1 else p) xs

def hits : List Bool → Nat
  | [] => 0
  | x :: xs => (if x then 1 else 0) + hits xs

theorem length (p : Nat) (xs : List Bool) :
    (owners p xs).length = xs.length + 1 := by
  induction xs generalizing p <;> simp_all [owners]

theorem cover (p q : Nat) (xs : List Bool) :
    q ∈ owners p xs ↔ p ≤ q ∧ q ≤ p + hits xs := by
  induction xs generalizing p with
  | nil => simp [owners, hits]; omega
  | cons x xs ih =>
    cases x <;> simp [owners, hits, ih] <;> omega

theorem order (p : Nat) (xs : List Bool) :
    (owners p xs).Pairwise (· ≤ ·) := by
  induction xs generalizing p with
  | nil => simp [owners]
  | cons x xs ih =>
    rw [owners, List.pairwise_cons]
    constructor
    · intro q h
      have lo := ((cover _ _ _).mp h).1
      split at lo <;> omega
    · exact ih _

-- Length of the first out-and-back interval measured in gaps, with
-- the terminal gap included.
def first : List Bool → Nat
  | [] => 1
  | x :: xs => if x then 1 else 1 + first xs

theorem cost (xs : List Bool) :
    first xs + hits xs ≤ xs.length + 1 := by
  induction xs with
  | nil => simp [first, hits]
  | cons x xs ih =>
    have pos : 1 ≤ first xs := by cases xs <;> simp [first]; split <;> omega
    cases x <;> simp [first, hits] <;> omega

#print axioms length
#print axioms cover
#print axioms order
#print axioms cost
end Lane
