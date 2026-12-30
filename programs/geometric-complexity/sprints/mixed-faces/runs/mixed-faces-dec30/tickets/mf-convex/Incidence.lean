import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace MixedPrice

/-- A scalar signal shared by any number of summands occurs at most
    once for each coordinate h. The middle premise is the dimension
    inequality for the cube on which those signals separate faces. -/
theorem incidence {J H S : Type*} [Fintype J] [Fintype H] [Fintype S]
    (need : J → H → Prop) (uses : H → S → Prop)
    [∀ j, DecidablePred (need j)] [∀ h, DecidablePred (uses h)]
    (d k : ℕ)
    (recover : ∀ j, d ≤ ∑ h, if need j h then 1 else 0)
    (separate : ∀ h, (∑ j, if need j h then 1 else 0 : ℕ) ≤
        ∑ s, if uses h s then 1 else 0)
    (reuse : ∀ s, (∑ h, if uses h s then 1 else 0 : ℕ) ≤ k) :
    Fintype.card J * d ≤ k * Fintype.card S := by
  calc
    _ = ∑ _ : J, d := by simp
    _ ≤ ∑ j, ∑ h, if need j h then 1 else 0 :=
      Finset.sum_le_sum (fun j _ => recover j)
    _ = ∑ h, ∑ j, if need j h then 1 else 0 := Finset.sum_comm
    _ ≤ ∑ h, ∑ s, if uses h s then 1 else 0 :=
      Finset.sum_le_sum (fun h _ => separate h)
    _ = ∑ s, ∑ h, if uses h s then 1 else 0 := Finset.sum_comm
    _ ≤ ∑ _ : S, k := Finset.sum_le_sum (fun s _ => reuse s)
    _ = _ := by simp [Nat.mul_comm]

#print axioms incidence
end MixedPrice
