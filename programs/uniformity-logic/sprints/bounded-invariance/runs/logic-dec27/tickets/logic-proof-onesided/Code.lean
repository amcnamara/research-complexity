import Std

namespace TableCode

-- Reading a word as a set of its one positions. The header is the
-- number of zeros in the payload, represented in fixed-width binary.
def sub : List Bool → List Bool → Prop
  | [], [] => True
  | x :: xs, y :: ys => (x = true → y = true) ∧ sub xs ys
  | _, _ => False

def zeros : List Bool → Nat
  | [] => 0
  | b :: xs => (if b then 0 else 1) + zeros xs

def value : List Bool → Nat
  | [] => 0
  | b :: xs => (if b then 1 else 0) + 2 * value xs

theorem payload {a b : List Bool} (h : sub a b) :
    zeros b ≤ zeros a ∧ (zeros a ≤ zeros b → a = b) := by
  induction a generalizing b with
  | nil => cases b <;> simp_all [sub, zeros]
  | cons x xs ih =>
    cases b with
    | nil => contradiction
    | cons y ys =>
      obtain ⟨p,q⟩ := h
      obtain ⟨le, eq⟩ := ih q
      cases x <;> cases y <;> simp [zeros] at p ⊢
      · exact ⟨le, eq⟩
      · constructor <;> intros <;> omega
      · exact ⟨le, eq⟩

theorem header {a b : List Bool} (h : sub a b) : value a ≤ value b := by
  induction a generalizing b with
  | nil => simp [value]
  | cons x xs ih =>
    cases b with
    | nil => contradiction
    | cons y ys =>
      obtain ⟨p,q⟩ := h
      have le := ih q
      cases x <;> cases y <;> simp [value] at p ⊢ <;> omega

theorem incomparable {a b ha hb : List Bool} (l : value ha = zeros a)
    (r : value hb = zeros b) (h : sub a b) (t : sub ha hb) : a = b := by
  have m := header t
  exact (payload h).2 (by omega)

-- Sum of the positive round numbers charged to the entries, counting
-- an entry once per unfinished round.
inductive Halving : Nat → Nat → Prop
  | done : Halving 0 0
  | step {n m s} : 0 < n → 2*m ≤ n → Halving m s → Halving n (n+s)

theorem unaryCost {r s : Nat} (run : Halving r s) :
    s ≤ 2*r ∧ (0 < r → s < 2*r) := by
  induction run with
  | done => omega
  | step positive half _ ih => omega

#print axioms incomparable
#print axioms unaryCost
end TableCode
