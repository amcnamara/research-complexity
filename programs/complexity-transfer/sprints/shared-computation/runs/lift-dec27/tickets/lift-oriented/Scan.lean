import Mathlib.Algebra.Field.Basic
import Mathlib.Algebra.BigOperators.Group.List.Basic
import Mathlib.Tactic.Ring

/-! Exact rectangular scan for the complemented product. -/
namespace Scan

variable {I K : Type} [Field K]

def pref (a : I → K) (s : List I) : K := (s.map a).prod

/-- The summands are indexed by the length of the passing suffix.
    A suffix of this list is the prefix in the actual test order. -/
def charge (a b : I → K) : List I → K
  | [] => 0
  | i :: s => charge a b s +
      (pref a s * (1 - a i)) * pref b s +
      (pref a s * a i) * (pref b s * (1 - b i))

theorem identity (a b : I → K) (s : List I) :
    charge a b s + pref a s * pref b s = 1 := by
  induction s with
  | nil => simp [charge, pref]
  | cons i s ih =>
    rw [charge, show pref a (i :: s) = a i * pref a s by simp [pref],
      show pref b (i :: s) = b i * pref b s by simp [pref]]
    calc
      _ = charge a b s + pref a s * pref b s := by ring
      _ = 1 := ih

theorem local_cover : ∀ a b : Bool,
    ((a && b) = false) ↔ a = false ∨ (a = true ∧ b = false) := by
  decide

theorem separate : ∀ a b a' b' : Bool,
    a ≠ b → a' ≠ b' → a ≠ a' → ((a && b') = true) ∨ (a' && b = true) := by
  decide

#print axioms identity
#print axioms local_cover
#print axioms separate
end Scan
