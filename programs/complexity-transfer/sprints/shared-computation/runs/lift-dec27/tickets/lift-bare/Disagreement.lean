import Mathlib.Data.Bool.Basic
import Mathlib.Algebra.Field.Basic

/-! Local maps for the bare pyramid with complementary tables. -/
namespace Disagreement

theorem rectangle (a a' b : Bool) (h : xor a b = xor a' b) : a = a' := by
  revert a a' b
  decide

/-- A common two-input Boolean operation cannot introduce a difference. -/
theorem fork (f : Bool → Bool → Bool) (p q r s : Bool)
    (h : f p q ≠ f r s) : p ≠ r ∨ q ≠ s := by
  by_cases h₁ : p = r
  · exact Or.inr fun h₂ => h (h₁ ▸ h₂ ▸ rfl)
  · exact Or.inl h₁

section
variable {α : Type} [DecidableEq α]

def gate (p : Bool) (x t : α) := p && decide (x = t)

theorem expand (p q : Bool) (x y : α) (diff : p ≠ q) :
    ∃ t : α, gate p x t ≠ gate q y t := by
  cases p <;> cases q <;> try contradiction
  · exact ⟨y, by simp [gate]⟩
  · exact ⟨x, by simp [gate]⟩

/-- The only rule allowed to fail sends a discrepancy of a guarded bit
    to a discrepancy of the guard, with the other successor blank. -/
theorem answer (p q : Bool) (x y t : α) :
    (gate p x t ≠ gate q y t ∧ decide (x = t) = decide (y = t)) ↔
      (p ≠ q ∧ x = t ∧ y = t) := by
  by_cases hx : x = t <;> by_cases hy : y = t <;> simp [gate, hx, hy]

end

/-- The right input can fork to a copy of the left input and the sum.
    The left input just continues into the copy. -/
theorem addition : ∀ u v : Bool, v = true → u = true ∨ xor u v = true := by
  decide

theorem linearity : ∀ a b c d : Bool,
    xor (xor a c) (xor b d) = xor (xor a b) (xor c d) := by
  decide

theorem exchange : ∀ u v : Bool, let s := xor u v
    let t := xor u s
    (t, xor t s) = (v, u) := by
  decide

/-- Subtract the word column from the spare column. -/
theorem isolate {K α : Type} [Field K] [DecidableEq α] (a t : α) (c d : K) :
    (c + d) - (c + d * (if a = t then 0 else 1)) = if a = t then d else 0 := by
  by_cases h : a = t <;> simp [h]

#print axioms rectangle
#print axioms fork
#print axioms expand
#print axioms answer
#print axioms addition
#print axioms linearity
#print axioms exchange
#print axioms isolate
end Disagreement
