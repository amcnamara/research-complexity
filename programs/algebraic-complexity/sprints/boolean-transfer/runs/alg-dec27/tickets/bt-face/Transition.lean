import Std

/-!
Two runs of the same layered deterministic test, in the same variable order.
State is allowed to encode the layer. Each step carries the two input bits.
The cost at that step depends only on the two local (state, bit) pairs.
-/

namespace Face

variable {S : Type} [DecidableEq S]

def diff {α : Type} [DecidableEq α] (a b : α) : Nat :=
  if a = b then 0 else 1

structure Step (S : Type) where
  next : S → Bool → S
  left : Bool
  right : Bool

def charge (t : Step S) (s u : S) : Nat :=
  diff t.left t.right + diff s u - diff (t.next s t.left) (t.next u t.right)

theorem local_identity (t : Step S) (s u : S) :
    charge t s u + diff (t.next s t.left) (t.next u t.right) =
      diff t.left t.right + diff s u := by
  unfold charge
  apply Nat.sub_add_cancel
  unfold diff
  by_cases h : s = u
  · subst u
    by_cases g : t.left = t.right
    · simp [g]
    · simp [g]
      split <;> omega
  · simp [h]
    split <;> split <;> omega

def distance : List (Step S) → Nat
  | [] => 0
  | t :: ts => diff t.left t.right + distance ts

def finalDiff : List (Step S) → S → S → Nat
  | [], s, u => diff s u
  | t :: ts, s, u => finalDiff ts (t.next s t.left) (t.next u t.right)

def total : List (Step S) → S → S → Nat
  | [], _, _ => 0
  | t :: ts, s, u =>
      charge t s u + total ts (t.next s t.left) (t.next u t.right)

theorem telescope (ts : List (Step S)) (s u : S) :
    total ts s u + finalDiff ts s u = distance ts + diff s u := by
  induction ts generalizing s u with
  | nil => simp [total, finalDiff, distance]
  | cons t ts ih =>
    have hs := ih (t.next s t.left) (t.next u t.right)
    have hl := local_identity t s u
    simp only [total, finalDiff, distance]
    omega

theorem unit_slack (ts : List (Step S)) (start : S) (rest : Nat)
    (different : finalDiff ts start start = 1) :
    rest + distance ts = 1 + (rest + total ts start start) := by
  have h := telescope ts start start
  have e : diff start start = 0 := by simp [diff]
  omega

-- The star contribution for an exact-one word, against a star of weight k.
-- overlap is their intersection size. Outside the star charge all differences.
theorem matching_star (k overlap : Nat) (hk : k ≠ 1)
    (ho : overlap ≤ 1) (hs : overlap ≤ k) :
    (1 - overlap) + (k - overlap) =
      1 + (if k = 0 then 0 else (k - 2) + 2 * (1 - overlap)) := by
  split <;> omega

#print axioms local_identity
#print axioms telescope
#print axioms unit_slack
#print axioms matching_star

end Face
