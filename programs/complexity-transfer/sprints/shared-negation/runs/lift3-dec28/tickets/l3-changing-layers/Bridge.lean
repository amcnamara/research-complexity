import Mathlib.Data.Nat.Basic

/-! Scalar checks for the conversion. No circuit representation is assumed. -/
namespace PartialReplay

/-- A selected sum and its two lower tests pin both operands. -/
theorem summands {r a R A : ℕ}
    (left : r ≤ R) (right : a ≤ A) (eq : r + a = R + A) :
    r = R ∧ a = A := by omega

def invTest (budget offset level others : ℕ) : Prop :=
  ∃ j, j < budget ∧ level ≤ offset + j ∧ j ≤ others

/-- Zero veto, hence all active tests in the same group are others. -/
theorem covered {budget offset level others : ℕ}
    (live : others < budget) (cap : level ≤ offset + others) :
    invTest budget offset level others :=
  ⟨others, live, cap, le_rfl⟩

/-- One veto. An arbitrarily large contribution from other groups is safe. -/
theorem stopped {budget offset level others : ℕ}
    (dominates : offset + min (others + 1) budget ≤ level) :
    ¬invTest budget offset level others := by
  rintro ⟨j, low, cap, feasible⟩
  omega

/-- A clause with a true trigger on a required negative has an active veto.
The conclusion only constrains the OR of terms for this slot. -/
theorem allStopped {I : Type} (budget offset others : I → ℕ)
    (trigger : I → Prop) (level : ℕ)
    (rule : ∀ i, trigger i →
      offset i + min (others i + 1) (budget i) ≤ level) :
    ¬∃ i, trigger i ∧ invTest (budget i) (offset i) level (others i) := by
  rintro ⟨i, hi, ok⟩
  exact stopped (rule i hi) ok

/-- A branch over a maximal negative needs correctness of the old
decision only when the conjunction fails. -/
theorem branch (m j g sign : Bool)
    (below : m = false → g = sign)
    (above : m = true → j = sign) :
    ((m && j) || ((!m) && (g || m))) = sign := by
  cases m <;> simp_all

/-- Identical histories determine identical scores. -/
theorem different {w r a b : ℕ} {X : Type}
    (decode : X → ℕ) (left right : X)
    (x : decode left = w + (r + a))
    (y : decode right = w + (r + b)) (ne : a ≠ b) :
    left ≠ right := by
  intro eq
  subst right
  omega

#print axioms summands
#print axioms covered
#print axioms stopped
#print axioms allStopped
#print axioms branch
#print axioms different
end PartialReplay
