import Mathlib.Data.Nat.Basic

/-! The projected edges used in a square without heads. Here an edge
means there exists a row in the table, regardless of read feasibility. -/
namespace ProjectedDelay
variable {Q : Type}

inductive Walk {X : Type} (R : X → X → Prop) : ℕ → X → X → Prop
  | nil (a : X) : Walk R 0 a a
  | cons {n : ℕ} {a b c : X} : R a b → Walk R n b c → Walk R (n+1) a c

private theorem append {X : Type} {R : X → X → Prop} {n m : ℕ} {a b c : X}
    (p : Walk R n a b) (r : Walk R m b c) : Walk R (n+m) a c := by
  induction p with
  | nil => rw [Nat.zero_add]; exact r
  | cons step _ ih => rw [Nat.succ_add]; exact .cons step (ih r)

inductive State (Q : Type) where
  | boundary (p : Q)
  | fill (p : Q) (i : ℕ)
  | back (p : Q)
  | carry (p : Q)
  | clear (p : Q)

open State

/-- A subrelation of the projection. No fill index above k is used. -/
inductive Shortcut (R : Q → Q → Prop) (k : ℕ) : State Q → State Q → Prop
  | enter {p q} : R p q → Shortcut R k (boundary p) (fill q k)
  | skip {p i} : i < k → Shortcut R k (fill p (i+1)) (fill p i)
  | turn {p} : Shortcut R k (fill p 0) (back p)
  | ready {p} : Shortcut R k (back p) (carry p)
  | loop {p} : Shortcut R k (carry p) (carry p)
  | erase {p} : Shortcut R k (carry p) (clear p)
  | leave {p} : Shortcut R k (clear p) (boundary p)

variable {R : Q → Q → Prop} {k : ℕ} {p q : Q}

private theorem skipAll (i : ℕ) (hi : i ≤ k) :
    Walk (Shortcut R k) i (fill p i) (fill p 0) := by
  induction i with
  | zero => exact .nil _
  | succ i ih => exact .cons (.skip hi) (ih (by omega))

private theorem loops (extra : ℕ) :
    Walk (Shortcut R k) extra (carry p) (carry p) := by
  induction extra with
  | zero => exact .nil _
  | succ n ih => exact .cons .loop ih

theorem oneEdge (h : R p q) (extra : ℕ) :
    Walk (Shortcut R k) (k+5+extra) (boundary p) (boundary q) := by
  have a : Walk (Shortcut R k) (k+1) (boundary p) (fill q 0) :=
    .cons (.enter h) (skipAll _ le_rfl)
  have b : Walk (Shortcut R k) (extra+2) (fill q 0) (carry q) :=
    .cons .turn (.cons .ready (loops extra))
  have c : Walk (Shortcut R k) 2 (carry q) (boundary q) :=
    .cons .erase (.cons .leave (.nil _))
  rw [show k+5+extra = k+1+(extra+2)+2 by omega]
  exact append (append a b) c

private theorem shortestLifts {n : ℕ} (path : Walk R n p q) :
    Walk (Shortcut R k) (n*(k+5)) (boundary p) (boundary q) := by
  induction path with
  | nil => rw [Nat.zero_mul]; exact .nil _
  | cons step _ ih =>
    rw [Nat.succ_mul, Nat.add_comm]
    exact append (oneEdge step 0) ih

theorem everyLength {n length : ℕ} (path : Walk R n p q) (pos : 0 < n)
    (ge : n*(k+5) ≤ length) :
    Walk (Shortcut R k) length (boundary p) (boundary q) := by
  cases path with
  | nil => omega
  | @cons m a b c step rest =>
    rw [Nat.succ_mul] at ge
    let extra := length - (m*(k+5)+(k+5))
    rw [show length = k+5+extra+m*(k+5) by unfold extra; omega]
    exact append (oneEdge step extra) (shortestLifts rest)

#print axioms oneEdge
#print axioms everyLength
end ProjectedDelay
