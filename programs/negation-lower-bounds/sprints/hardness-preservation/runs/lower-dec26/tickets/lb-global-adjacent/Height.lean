import Mathlib.Data.Fintype.Card
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace Adjacent
open Finset

/-- Total growth above the two degree levels splits between promotions
    and the tail above the higher degree. -/
theorem split (a b excess d : ℕ) (t : b + excess = a + 2 * d)
    (dominates : a ≤ b) : (b - a) + excess = 2 * d := by
  omega

/-- Under an exact candidate list for minimum degrees, only edges at
    vertices of positive slack can receive omission permissions. -/
theorem incidence_budget {V E : Type} [Fintype V] [DecidableEq E]
    (stars : V → Finset E) (need : V → ℕ) (r d : ℕ) (choices : Finset E)
    (bounded : ∀ i, need i ≤ r+1)
    (fits : ∀ i, need i ≤ (stars i).card)
    (total : ∑ i, (stars i).card = (∑ i, need i) + 2*d)
    (permits : ∀ e ∈ choices, ∃ i, e ∈ stars i ∧
        need i ≤ ((stars i).erase e).card) :
    choices.card ≤ (r+2) * (2*d) := by
  classical
  let load := fun i => (stars i).card - need i
  let allowed := fun i => if need i < (stars i).card then stars i else ∅
  have expansion : ∑ i, load i + ∑ i, need i = ∑ i, (stars i).card := by
    rw [← sum_add_distrib]
    exact sum_congr rfl fun i _ => Nat.sub_add_cancel (fits i)
  have weight : ∑ i, load i = 2 * d := by omega
  have cover : choices ⊆ univ.biUnion allowed := by
    intro e he
    obtain ⟨i, hi, hdeg⟩ := permits e he
    rw [card_erase_of_mem hi] at hdeg
    have hp : 0 < (stars i).card := card_pos.mpr ⟨e, hi⟩
    have hlt : need i < (stars i).card := by omega
    exact mem_biUnion.mpr ⟨i, mem_univ i, by simpa [allowed, hlt] using hi⟩
  calc
    choices.card ≤ (univ.biUnion allowed).card := card_le_card cover
    _ ≤ ∑ i, (allowed i).card := card_biUnion_le
    _ ≤ ∑ i, (r+2) * load i := by
      apply sum_le_sum
      intro i _
      by_cases hi : need i < (stars i).card
      · simp only [allowed, if_pos hi]
        have h1 : 1 ≤ load i := by dsimp [load]; omega
        have h2 := Nat.mul_le_mul_left (r+1) h1
        rw [Nat.mul_one] at h2
        have h3 : load i + need i = (stars i).card := Nat.sub_add_cancel (fits i)
        have h4 := bounded i
        rw [Nat.succ_mul]
        omega
      · simp [allowed, hi]
    _ = (r+2) * (2*d) := by rw [← mul_sum, weight]

/-- If p pins have already switched from low to high, the remaining
    promotion count drops by exactly p. -/
theorem free_gap (a b fixed p : ℕ)
    (ha : fixed ≤ a) (hb : fixed+p ≤ b)
    (free : a-fixed ≤ b-(fixed+p)) :
    b-a = p + (b-(fixed+p) - (a-fixed)) := by omega

#print axioms split
#print axioms incidence_budget
#print axioms free_gap
end Adjacent
