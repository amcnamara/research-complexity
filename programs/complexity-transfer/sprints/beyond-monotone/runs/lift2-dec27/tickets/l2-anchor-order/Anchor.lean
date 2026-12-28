import Mathlib.Data.Bool.Basic

/-! Local checks for the two anchor identities and the path argument. -/
namespace Anchor

def value (x t s : Bool) := t ^^ (x && s)

theorem commonBob (x t s t₀ s₀ : Bool) :
    value x t s = (value x t₀ s₀ ^^ (t ^^ t₀)) ^^ (x && (s ^^ s₀)) := by
  cases x <;> cases t <;> cases s <;> cases t₀ <;> cases s₀ <;> decide

theorem commonAlice (x a t s : Bool) :
    value x t s = value a t s ^^ ((x ^^ a) && s) := by
  cases x <;> cases a <;> cases t <;> cases s <;> decide

/-- A word with at most one zero. -/
def heavy (a b c : Bool) : Prop :=
  (a = true ∧ b = true) ∨ (a = true ∧ c = true) ∨ (b = true ∧ c = true)

/-- Two such slope masks cannot differ on every edge of the path. -/
theorem commonEdge (a b c d e f : Bool) (h : heavy a b c) (i : heavy d e f) :
    a = d ∨ b = e ∨ c = f := by
  rcases h with h | h | h <;> rcases i with i | i | i <;> simp_all

/-- Correctness at the two internal vertices determines all three
products from the Alice word and the specified internal parities.
The two candidate heavy masks need not agree. -/
theorem determined (x y z a b c d e f : Bool)
    (h : heavy a b c) (i : heavy d e f)
    (p : ((x && a) ^^ (y && b)) = ((x && d) ^^ (y && e)))
    (q : ((y && b) ^^ (z && c)) = ((y && e) ^^ (z && f))) :
    (x && a) = (x && d) ∧ (y && b) = (y && e) ∧ (z && c) = (z && f) := by
  have hj := commonEdge a b c d e f h i
  clear h i
  have ht : (x && a) = (x && d) ∨ (y && b) = (y && e) ∨ (z && c) = (z && f) := by
    rcases hj with hj | hj | hj <;> simp [hj]
  generalize (x && a) = x₁ at p ht ⊢
  generalize (x && d) = x₂ at p ht ⊢
  generalize (y && b) = y₁ at p q ht ⊢
  generalize (y && e) = y₂ at p q ht ⊢
  generalize (z && c) = z₁ at q ht ⊢
  generalize (z && f) = z₂ at q ht ⊢
  cases x₁ <;> cases x₂ <;> cases y₁ <;> cases y₂ <;> cases z₁ <;> cases z₂ <;>
    simp_all

#print axioms commonBob
#print axioms commonAlice
#print axioms commonEdge
#print axioms determined
end Anchor
