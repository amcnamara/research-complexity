import Mathlib.Data.Fintype.Card
import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace OrbitBlocks
open Finset

variable {I : Type}

/-- A purported matching of nonnegative-surplus pairs cannot include
    an edge larger than the total surplus. -/
theorem prune [Fintype I] (a b : I → ℕ) (d : ℕ) (ok : I → I → Prop)
    (total : ∑ i, b i = (∑ i, a i) + d)
    (p : Equiv.Perm I) (ordered : ∀ i, a i ≤ b (p i))
    (adj : ∀ i, ok i (p i) ∨ a i + d < b (p i)) :
    ∀ i, ok i (p i) := by
  have hs : ∑ i, (b (p i) - a i) + ∑ i, a i = ∑ i, b i := by
    rw [← sum_add_distrib, ← Equiv.sum_comp p b]
    exact sum_congr rfl fun i _ => Nat.sub_add_cancel (ordered i)
  intro i
  have hh : b (p i) - a i ≤ ∑ j, (b (p j) - a j) :=
    single_le_sum (f := fun j => b (p j) - a j)
      (fun _ _ => Nat.zero_le _) (mem_univ i)
  exact (adj i).resolve_right (by omega)

/-- A physical child passes on prescribed left roles and may pass on
    the right only inside the Hall neighbourhood. -/
theorem threshold [DecidableEq I] (U V : Finset I) (bad : V.card < U.card)
    (p q : Equiv.Perm I) (pos neg : Finset I)
    (yes : ∀ i ∈ U, p i ∈ pos)
    (no : ∀ i, q i ∈ neg → i ∈ V) :
    U.card ≤ pos.card ∧ neg.card < U.card := by
  constructor
  · exact card_le_card_of_injOn p yes p.injective.injOn
  · have sub : neg ⊆ V.image q := by
      intro j hj
      obtain ⟨i, rfl⟩ := q.surjective j
      exact mem_image.mpr ⟨i, no i hj, rfl⟩
    exact lt_of_le_of_lt ((card_le_card sub).trans card_image_le) bad

/-- In a product of two independent changes the four vertex degrees
    have zero mixed difference. Clique membership cannot depend on both. -/
theorem one_axis (a b c d k : ℕ) (pos : 0 < k)
    (ha : a = 0 ∨ a = k) (hb : b = 0 ∨ b = k)
    (hc : c = 0 ∨ c = k) (hd : d = 0 ∨ d = k)
    (rect : a + d = b + c) :
    (a = b ∧ c = d) ∨ (a = c ∧ b = d) := by
  omega

#print axioms prune
#print axioms threshold
#print axioms one_axis
end OrbitBlocks
