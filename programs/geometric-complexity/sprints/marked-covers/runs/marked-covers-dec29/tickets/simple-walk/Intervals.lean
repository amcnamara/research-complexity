import Std

namespace TimeOrder

/-- Count incidences at z before suppressing already present chords.
    The Boolean is true exactly when the next peel is from the left. -/
def hits (z : Nat) : Nat → Nat → Nat → Bool → Nat
  | 0, _, _, _ => 0
  | f+1, a, b, left =>
    if a+1 < b then
      (if z = a ∨ z = b then 1 else 0) +
        if left then hits z f (a+1) b false else hits z f a (b-1) true
    else 0

theorem incident (z f a b : Nat) (left : Bool) :
    hits z f a b left ≤ 2 ∧
    (z < a ∨ b < z → hits z f a b left = 0) ∧
    (z = (if left then a else b) → hits z f a b left ≤ 1) := by
  induction f generalizing a b left with
  | zero => simp [hits]
  | succ f ih =>
    have il := ih (a+1) b false
    have ir := ih a (b-1) true
    simp only [Bool.false_eq_true, if_true, if_false] at il ir
    cases left <;> simp only [hits, Bool.false_eq_true, if_true, if_false] <;>
      split <;> try split
    all_goals omega

/-- Positions of an arm in the local time order, starting just after a. -/
inductive Increasing (r : Nat) : Nat → List Nat → Prop where
  | nil {a} (bound : a ≤ r) : Increasing r a []
  | cons {a b tail} (lt : a < b) (rest : Increasing r b tail) :
      Increasing r a (b :: tail)

def work (a : Nat) : List Nat → Nat
  | [] => 0
  | b :: bs => b-a + work b bs

def charge (z a : Nat) : List Nat → Nat
  | [] => 0
  | b :: bs => hits z (b-a) a b true + charge z b bs

theorem arm {r a : Nat} {xs : List Nat} (z : Nat) (h : Increasing r a xs) :
    a + work a xs ≤ r ∧ charge z a xs ≤ 4 ∧
    (z < a → charge z a xs = 0) ∧ (z = a → charge z a xs ≤ 2) := by
  induction h with
  | nil bound => simp [work, charge, bound]
  | @cons a b tail lt _ ih =>
    have one := incident z (b-a) a b true
    simp only [charge, work]
    omega

#print axioms incident
#print axioms arm

end TimeOrder
