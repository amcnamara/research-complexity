import Std

namespace Fixed

def clip (m r s : Nat) (h : Bool) : Bool :=
  decide (s > m+r) || (decide (s ≥ m) && h)

def down (a : Nat → Nat) (top : Nat) : Prop :=
  ∀ i j, i ≤ j → j ≤ top → j ≤ a j → i ≤ a i

theorem fromSlope (a : Nat → Nat) (top : Nat)
    (slope : ∀ i j, i ≤ j → j ≤ top → a j + i ≤ a i + j) :
    down a top := by
  intro i j hij hj good
  have h := slope i j hij hj
  omega

theorem sparse (m k w r : Nat) (a : Nat → Nat) (small : w ≤ k)
    (ord : down a (m+(r+1)))
    (accepted : clip m r (w + a (m-w)) true = true) :
    m-k ≤ a (m-k) := by
  have lower : m ≤ w + a (m-w) := by
    apply Classical.byContradiction
    intro lt
    have high : ¬w + a (m-w) > m+r := by omega
    simp [clip, high, show ¬(w + a (m-w) ≥ m) from lt] at accepted
  exact ord (m-k) (m-w) (by omega) (by omega) (by omega)

theorem dense (m k w r : Nat) (a : Nat → Nat)
    (large : k+(r+1) ≤ w)
    (ord : down a (m+(r+1)))
    (rejected : clip m r (w + a (m+(r+1)-w)) false = false) :
    a (m-k) < m-k := by
  have upper : w + a (m+(r+1)-w) ≤ m+r := by simpa [clip] using rejected
  apply Classical.byContradiction
  intro bad
  have h := ord (m+(r+1)-w) (m-k) (by omega) (by omega) (by omega)
  omega

def next (lo hi y : Bool) : Bool := lo || (hi && y)

def fold : List (Bool × Bool) → Bool → Bool
  | [], y => y
  | p :: rest, y => next p.1 p.2 (fold rest y)

/- The trace is truthful while it is still live. Nothing is assumed
   of the tail after a decision. -/
inductive Trace (target final : Bool) : List (Bool × Bool) → Prop where
  | endEq (eq : target = final) : Trace target final []
  | pass {xs} (t : Trace target final xs) : Trace target final ((false,true)::xs)
  | stop (xs) : Trace target final ((target,target)::xs)

theorem override {target final : Bool} {xs : List (Bool × Bool)}
    (tr : Trace target final xs) (y : Bool) :
    fold xs y = target ∨ (target = final ∧ fold xs y = y) := by
  induction tr with
  | endEq eq => exact .inr ⟨eq, rfl⟩
  | pass _ ih => simpa [fold, next] using ih
  | stop xs => left; cases target <;> simp [fold, next]

#print axioms fromSlope
#print axioms sparse
#print axioms dense
#print axioms override
end Fixed
