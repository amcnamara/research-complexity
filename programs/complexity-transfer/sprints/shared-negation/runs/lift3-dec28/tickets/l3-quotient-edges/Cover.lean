import Mathlib.Data.Nat.Basic

namespace QuotientEdges

/-- Two admissible draws cannot together cover a connected m-set. -/
theorem sparseUnion (m first second : ℕ)
    (a : 3 * first < m) (b : 3 * second < m) : first + second < m := by omega

/-- Number of extra successes in the conditioned tail estimate. -/
theorem forced (m t hits : ℕ) (size : 12 * t ≤ m) (bad : m ≤ 3 * hits) :
    m ≤ 4 * (hits - t) := by omega

/-- Opposite isolated colors on every pair cannot be chosen. -/
theorem sixCycle (a b c : Bool) : a = b ∨ a = c ∨ b = c := by
  cases a <;> cases b <;> cases c <;> simp

/-- If neither extension drops a one then their isolated colors differ.
    h and !h are the selected sides on the old ordered labels. -/
theorem pairForcesOpposite (h a b : Bool)
    (first : h = true → a = true ∧ b = false)
    (second : h = false → a = false ∧ b = true) : a ≠ b := by
  cases h <;> simp_all

/-- At most one twenty-fourth failures still force a linear number of words.
    The integral lower bound has been cleared of denominators. -/
theorem errors (n b changes : ℕ) (low : 24 * b ≤ n)
    (expected : n ≤ 12 * b + 12 * changes) : n ≤ 24 * changes := by omega

#print axioms sparseUnion
#print axioms forced
#print axioms sixCycle
#print axioms pairForcesOpposite
#print axioms errors
end QuotientEdges
