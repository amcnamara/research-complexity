import Mathlib.Algebra.Group.Defs
import Mathlib.Data.Fintype.Basic
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Linarith

/-! Finite ternary cover, parity lift and the numerical slice obstruction.
The geometric slicing and the partition of the symbols into buckets are separate. -/
namespace Eight

def avoids (a b c d x y z w : Fin 3) : Prop :=
  x ≠ a ∧ y ≠ b ∧ z ≠ c ∧ w ≠ d

instance (a b c d x y z w : Fin 3) : Decidable (avoids a b c d x y z w) := by
  unfold avoids
  infer_instance

theorem path_cover : ∀ x y z w : Fin 3,
    avoids 2 2 2 2 x y z w ∨ avoids 2 2 1 0 x y z w ∨
    avoids 2 1 0 1 x y z w ∨ avoids 1 0 1 2 x y z w ∨
    avoids 1 0 2 0 x y z w ∨ avoids 0 1 2 2 x y z w ∨
    avoids 0 1 1 0 x y z w ∨ avoids 0 2 0 1 x y z w := by decide

/-- Send two entries per complete triple. The three fixed answers are the
two entries and their sum. -/
theorem parity {A : Type} [AddCommGroup A] (a b c : A) (i : Fin 3) :
    ∃ x y : A, (i ≠ 0 → x = a) ∧ (i ≠ 1 → y = b) ∧ (i ≠ 2 → x + y = c) := by
  fin_cases i
  · exact ⟨c - b, b, by simp⟩
  · exact ⟨a, c - a, by simp⟩
  · exact ⟨a, b, by simp⟩

theorem lower {h k l₁ l₂ l₃ m : ℕ} (h₁ : h ≤ k * l₁)
    (h₂ : h * l₁ ≤ k * l₂) (h₃ : h * l₂ ≤ k * l₃)
    (h₄ : h * l₃ ≤ k * m) (bound : m ≤ 10) : 2 * h ≤ 3 * k := by
  by_contra! tooSmall
  have start : 2 ≤ l₁ := by
    by_contra! low
    have hle : l₁ ≤ 1 := by omega
    nlinarith [Nat.mul_le_mul_left k hle]
  have next : 4 ≤ l₂ := by
    by_contra! low
    have hle : l₂ ≤ 3 := by omega
    nlinarith [Nat.mul_le_mul_left h start, Nat.mul_le_mul_left k hle]
  have last : 7 ≤ l₃ := by
    by_contra! low
    have hle : l₃ ≤ 6 := by omega
    nlinarith [Nat.mul_le_mul_left h next, Nat.mul_le_mul_left k hle]
  nlinarith [Nat.mul_le_mul_left h last, Nat.mul_le_mul_left k bound]

#print axioms path_cover
#print axioms parity
#print axioms lower
end Eight
