import Mathlib.Data.Nat.Basic
import Mathlib.Tactic.Linarith

namespace DependentClipping

/-- Coarse on a closed row, exact on an open row. -/
def score (D r t : ℕ) (active : Bool) : ℕ :=
  D * r + if active then t else D * (t / D)

/-- The two types of positive lower bounds realize the score exactly. -/
theorem cuts (D r t a : ℕ) (active : Bool) :
    a ≤ score D r t active ↔
      (a ≤ D * r + D * (t / D)) ∨ (active = true ∧ a ≤ D * r + t) := by
  cases active
  · simp [score]
  · have le := Nat.mul_div_le t D
    simp only [score, if_true, true_and]
    omega

theorem recover (D r t i j : ℕ) (active : Bool) (h : 0 < D)
    (same : D * i + j = score D r t active)
    (first : i < r ∨ (i = r ∧ active = true))
    (second : j ≤ t) :
    active = true ∧ i = r ∧ j = t := by
  rcases first with lt | ⟨rfl, on⟩
  · have mul := Nat.mul_le_mul_left D (Nat.succ_le_of_lt lt)
    rw [Nat.mul_succ] at mul
    have div := Nat.div_add_mod t D
    have rem := Nat.mod_lt t h
    cases active <;> simp [score] at same <;> omega
  · subst active
    simp [score] at same
    exact ⟨rfl, rfl, same⟩

/-- The three fallback regions are ordered by two raw positive pin tests. -/
def aux (q p : ℕ) (extra pinned : Bool) : ℕ :=
  if extra then q + 1 + p else if pinned then q else p

theorem auxCut (q p j : ℕ) (extra pinned : Bool) (hp : p < q) :
    j ≤ aux q p extra pinned ↔
    (j ≤ q ∧ (extra = true ∨ pinned = true ∨ j ≤ p)) ∨
    (extra = true ∧ j ≤ q + 1 + p) := by
  cases extra <;> cases pinned <;> simp [aux] <;> omega

#print axioms cuts
#print axioms recover
#print axioms auxCut
end DependentClipping
