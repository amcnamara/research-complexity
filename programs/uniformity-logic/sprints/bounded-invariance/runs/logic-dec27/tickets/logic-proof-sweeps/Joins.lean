import Std

namespace SweepRegisters

-- One Boolean per rank, true when its insertion lies on the left of
-- the physical cut. The virtual position before the first bit is right.
def switches (prev : Bool) : List Bool → Nat
  | [] => 0
  | b :: bs => (if prev = b then 0 else 1) + switches b bs

def starts (prev : Bool) : List Bool → Nat
  | [] => 0
  | b :: bs => (if !prev && b then 1 else 0) + starts b bs

theorem changes (xs : List Bool) (prev : Bool) :
    switches prev xs ≤ 2 * starts prev xs + (if prev then 1 else 0) := by
  induction xs generalizing prev with
  | nil => simp [switches]
  | cons b bs ih =>
    have f := ih b
    cases prev <;> cases b <;> simp [starts, switches] at * <;> omega

theorem crossing (xs : List Bool) (r : Nat) (h : starts false xs ≤ r) :
    switches false xs ≤ 2*r := by
  simpa using Nat.le_trans (by simpa using changes xs false :
    switches false xs ≤ 2*starts false xs) (Nat.mul_le_mul_left 2 h)

-- Long-register counts just after each update, starting with count zero.
inductive Update
  | create
  | merge
  | other

def inc : Update → Nat
  | .create => 1
  | _ => 0

def dec : Update → Nat
  | .merge => 1
  | _ => 0

def total (f : Nat → Nat) : Nat → Nat
  | 0 => 0
  | n+1 => total f n + f n

theorem balance (live : Nat → Nat) (op : Nat → Update) (init : live 0 = 0)
    (step : ∀ t, live (t+1) + dec (op t) = live t + inc (op t)) (n : Nat) :
    total (fun t => inc (op t)) n =
      live n + total (fun t => dec (op t)) n := by
  induction n with
  | zero => simp [init, total]
  | succ n ih =>
    have h := step n
    simp only [total]
    omega

-- A prepend extends the left-growing stream, an append the right one.
theorem ends {α : Type} (l r : List α) (b : α) :
    (l ++ [b]).reverse ++ r = b :: (l.reverse ++ r) ∧
    l.reverse ++ (r ++ [b]) = (l.reverse ++ r) ++ [b] := by
  simp

#print axioms crossing
#print axioms balance
#print axioms ends
end SweepRegisters
