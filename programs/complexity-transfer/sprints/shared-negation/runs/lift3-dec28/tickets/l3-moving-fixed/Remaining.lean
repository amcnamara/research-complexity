import Mathlib.Data.Set.Basic
import Mathlib.Data.Nat.Basic

namespace Remaining

def key (m h tail : ℕ) := m*h+tail

theorem keyOrder {m a b i j : ℕ} (lt : a < b) (small : i < m) :
    key m a i < key m b j := by
  have le := Nat.mul_le_mul_left m (show a+1 ≤ b by omega)
  rw [Nat.mul_succ] at le
  unfold key
  omega

theorem sameFlag {m a b i j k : ℕ}
    (sk : k < m) (sj : j < m)
    (left : key m a i < key m b j)
    (right : key m b j < key m a k) : a = b := by
  rcases lt_trichotomy a b with l|e|g
  · exact False.elim (not_lt_of_ge (keyOrder l sk).le right)
  · exact e
  · exact False.elim (not_lt_of_ge (keyOrder g sj).le left)

theorem masked (A D X : Prop) (inactive : ¬(A ∧ ¬D)) :
    D ∨ (A ∧ X) ↔ D := by tauto

/-- At most b flag changes remove at most b comparisons from a chain. -/
theorem surviving (bad good : ℕ → ℕ)
    (start : bad 0 + good 0 = 0)
    (step : ∀ j, bad (j+1)+good (j+1) = bad j+good j+1)
    (m b : ℕ) (budget : bad m ≤ b) : m ≤ good m + b := by
  have eq : ∀ j, bad j + good j = j := by
    intro j
    induction j with
    | zero => exact start
    | succ j ih => rw [step,ih]
  have := eq m
  omega

#print axioms keyOrder
#print axioms sameFlag
#print axioms masked
#print axioms surviving
end Remaining
