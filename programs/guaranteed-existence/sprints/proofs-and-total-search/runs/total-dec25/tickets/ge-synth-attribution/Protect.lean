import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Bool.Basic
import Mathlib.Tactic.Ring

/-! Auxiliary-only cuts and the sign-group root relations.
    All identities precede the probabilistic choice in normal.md. -/
namespace ProtectedCuts
open Finset

/-- On a term refining the violation, every old falsifying literal is one
    whenever the term is nonzero. The new cut values need not be monotone. -/
theorem lift (n : ℕ) (w : ℤ) (r y : ℕ → ℤ)
    (extend : ∀ i < n, w * r i = w) :
    w * (1 - y 0) + w * y n +
      ∑ i ∈ range n, (w * r i * y i * (1 - y (i+1)) -
        w * (1 - y i) * y (i+1)) = w := by
  induction n with
  | zero =>
    simp only [range_zero, sum_empty]
    ring
  | succ n ih =>
    specialize ih (fun i hi => extend i (Nat.lt_succ_of_lt hi))
    rw [sum_range_succ, extend n (Nat.lt_succ_self n)]
    calc
      _ = w * (1 - y 0) + w * y n +
          ∑ i ∈ range n, (w * r i * y i * (1 - y (i+1)) -
            w * (1 - y i) * y (i+1)) := by ring
      _ = w := ih

def pref (r : ℕ → Bool) : ℕ → Bool
  | 0 => true
  | n+1 => pref r n && r n

theorem endpoint (r : ℕ → Bool) (n : ℕ) :
    pref r n = true ↔ ∀ i < n, r i = true := by
  induction n with
  | zero => simp [pref]
  | succ n ih => simp [pref, ih, Nat.forall_lt_succ_right]

theorem interior (r : ℕ → Bool) (i : ℕ) :
    (pref r i && !(pref r (i+1)) && r i) = false ∧
    (!(pref r i) && pref r (i+1)) = false := by
  simp only [pref]
  cases pref r i <;> cases r i <;> decide

/-- The new root triple indexed by its first share, in violation form. -/
def badRoot (k v x a b : Bool) : Bool :=
  (x == v) && (a == k) && ((a ^^ b) != v)

theorem projection : ∀ k v x : Bool, badRoot k v x x false = false := by decide

theorem privateRoot : ∀ k v : Bool,
    let b := k ^^ (!v)
    badRoot k v v k b = true ∧ badRoot (!k) v v k b = false ∧
      (k ^^ b) = !v := by decide

theorem recovered : ∀ v x a b r : Bool,
    badRoot false v x a b = false → badRoot true v x a b = false →
    ((a ^^ b) = v → r = v) → x = v → r = v := by decide

end ProtectedCuts

#print axioms ProtectedCuts.lift
#print axioms ProtectedCuts.endpoint
#print axioms ProtectedCuts.interior
#print axioms ProtectedCuts.projection
#print axioms ProtectedCuts.privateRoot
#print axioms ProtectedCuts.recovered
