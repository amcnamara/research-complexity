import Mathlib.Data.Finset.Card
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace WallReversals

/-- The split count for a data bits preceding a tail of q bits, with
    h equally sized blocks of size b. -/
theorem capacity (h b q : ℝ) :
    (h*b + q)^2 - q^2 - h*b^2 = h*(h-1)*b^2 + 2*h*b*q := by
  ring

/-- Only disagreements with the complementary filling and the two tie lists
can remove strict oppositions at the common centers. -/
theorem commonCore {ι : Type*} [Fintype ι] [DecidableEq ι]
    (core bad left right : Finset ι)
    (cover : ∀ i, i ∈ core ∨ i ∈ bad ∨ i ∈ left ∨ i ∈ right)
    (z r : ℕ) (hl : left.card ≤ z) (hr : right.card ≤ z) (hb : bad.card ≤ r) :
    Fintype.card ι ≤ core.card + 2*z + r := by
  have h : Finset.univ ⊆ core ∪ (bad ∪ (left ∪ right)) := by
    intro i _
    simpa only [Finset.mem_union] using cover i
  have hc := Finset.card_le_card h
  rw [Finset.card_univ] at hc
  have h₁ := Finset.card_union_le core (bad ∪ (left ∪ right))
  have h₂ := Finset.card_union_le bad (left ∪ right)
  have h₃ := Finset.card_union_le left right
  omega

/-- At most a 2^(-k) fraction can have k extra ties above the average
    binary-subcube budget, here stated for counts and k = 2. -/
theorem heavy (n t m : ℝ) (ht : 0 < t) (bound : m * (4*t) ≤ n*t) :
    4*m ≤ n := by
  apply le_of_mul_le_mul_right _ ht
  linarith only [bound]

#print axioms capacity
#print axioms commonCore
#print axioms heavy
end WallReversals
