import Std

/-! Exact finite sums of the two positive threshold tests. -/
namespace LiteralVotes

structure Row where
  A : Bool
  B : Bool
  G : Bool
  P : Bool
  Q : Bool

def switch (a b c : Bool) : Bool := a || (b && c)

def live (H : Bool) (r : Row) : Prop :=
  r.A = false → r.B = true → (!r.G) = (if H then r.Q else r.P)

def ones (rows : List Row) (test : Row → Bool) : Nat :=
  (rows.map (fun r => (test r).toNat)).sum

def source (r : Row) := switch r.A r.B (!r.G)
def left (r : Row) := switch r.A r.B r.P
def right (r : Row) := switch r.A r.B r.Q

theorem one (H : Bool) (r : Row) (ok : live H r) :
    source r = (if H then right r else left r) := by
  rcases r with ⟨a,b,g,p,q⟩
  cases a <;> cases b <;> cases H <;>
    simp_all [live, source, switch, left, right]

theorem counts (H : Bool) (rows : List Row)
    (ok : ∀ r ∈ rows, live H r) :
    ones rows source = if H then ones rows right else ones rows left := by
  induction rows with
  | nil => simp [ones]
  | cons r rs ih =>
    have h := one H r (ok r (by simp))
    have t := ih (fun q hq => ok q (by simp [hq]))
    cases H <;> simp_all [ones]

def cuts (n : Nat) (p : Nat → Prop) [DecidablePred p] : Nat :=
  ((List.range n).map (fun i => (decide (p (i+1))).toNat)).sum

theorem appendSum (xs ys : List Nat) : (xs ++ ys).sum = xs.sum + ys.sum := by
  induction xs with
  | nil => simp
  | cons x xs hx => simp [hx, Nat.add_assoc]

theorem initialSegment (n t : Nat) : cuts n (fun j => j ≤ t) = min n t := by
  induction n with
  | zero => simp [cuts]
  | succ n ih =>
    unfold cuts at *
    rw [List.range_succ, List.map_append, appendSum, ih]
    by_cases h : n+1 ≤ t <;> simp [h] <;> omega

def offer (H : Bool) (a b h : Nat) (j : Nat) : Prop :=
  j ≤ b ∨ (H = true ∧ j ≤ a+h)

instance (H : Bool) (a b h : Nat) : DecidablePred (offer H a b h) :=
  fun _ => by unfold offer; infer_instance

theorem excess (H : Bool) (a b k h : Nat) (ha : a ≤ k) (hb : b ≤ k) :
    cuts (k+h) (offer H a b h) =
      (if H then a+h else b) + (if H then b-(a+h) else 0) := by
  let t := if H then max b (a+h) else b
  have pred : offer H a b h = (fun j => j ≤ t) := by
    funext j
    apply propext
    cases H <;> simp [offer, t] <;> omega
  have eq : cuts (k+h) (offer H a b h) = cuts (k+h) (fun j => j ≤ t) := by
    unfold cuts
    congr 1
    apply List.map_congr_left
    intro i _
    have e := congrFun pred (i+1)
    simp [e]
  rw [eq, initialSegment]
  cases H <;> simp [t] <;> omega

#print axioms counts
#print axioms excess

end LiteralVotes
