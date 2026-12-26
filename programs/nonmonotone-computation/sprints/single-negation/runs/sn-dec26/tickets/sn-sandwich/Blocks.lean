import Mathlib.Order.Monotone.Basic
import Mathlib.Order.BoundedOrder.Basic

/-! Restrict the selector to (0,1). A block has base test p = P ∧ M,
collision test b, enabled bit j, and prescribed positives / negatives.
The entire zero cofactor is (∃ p) ∧ (∃ b). -/
namespace Sandwich.Blocks

variable {I X : Type} [DecidableEq I] [Preorder X] [OrderBot X]

def single (i : I) (x : X) : I → X := fun t => if t = i then x else ⊥

theorem forced (p b j yes no : X → Prop)
    (zero : ¬b ⊥) (miss : ∀ x, yes x → p x ∧ ¬b x)
    (excluded : ∀ x, no x → ¬j x)
    (J : (I → X) → Prop) (inc : Monotone J)
    (lower : ∀ v, (((∃ i, p (v i)) ∧ (∃ i, b (v i))) ∨ J v) ↔ (∃ i, p (v i)))
    (upper : ∀ v, J v → ∃ i, j (v i))
    (v : I → X) (valid : ∀ i, yes (v i) ∨ no (v i)) :
    J v ↔ ∃ i, yes (v i) := by
  constructor
  · intro good
    obtain ⟨i, ji⟩ := upper v good
    exact ⟨i, (valid i).resolve_right fun n => excluded _ n ji⟩
  · rintro ⟨i, hi⟩
    obtain ⟨pp, nb⟩ := miss _ hi
    have le : single i (v i) ≤ v := by
      intro t
      by_cases ht : t = i
      · simp [single, ht]
      · simp [single, ht]
    have pos : ∃ t, p (single i (v i) t) := ⟨i, by simpa [single] using pp⟩
    apply inc le
    rcases (lower _).mpr pos with ⟨_, t, bad⟩ | done
    · by_cases h : t = i
      · exact (nb (by simpa [single, h] using bad)).elim
      · exact (zero (by simpa [single, h] using bad)).elim
    · exact done

#print axioms forced

end Sandwich.Blocks
