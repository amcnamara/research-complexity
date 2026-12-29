import Mathlib.Data.Finset.Card
import Mathlib.Algebra.Order.BigOperators.Group.Finset

/- Independent incidence argument. Each candidate accounts for
   a set of pairs. No first-coordinate uniqueness across the entire
   input is assumed. -/
namespace Matches
open Finset

variable {I U : Type} [DecidableEq U] {k t : ℕ}

private def loss (k : ℕ) : ℕ → ℕ
  | 0 => 0
  | n+1 => loss k n + n*k

private theorem cover (f : I → Finset U) (s : Finset I)
    (large : ∀ i ∈ s, t ≤ (f i).card)
    (small : ∀ i ∈ s, ∀ j ∈ s, i ≠ j → (f i ∩ f j).card ≤ k) :
    s.card * t ≤ (s.biUnion f).card + loss k s.card := by
  classical
  induction s using Finset.induction_on with
  | empty => simp [loss]
  | @insert a s fresh ih =>
    have old : ∀ i ∈ s, i ∈ insert a s := fun _ h => mem_insert_of_mem h
    have new : a ∈ insert a s := mem_insert_self a s
    have before := ih (fun i hi => large i (old i hi))
      (fun i hi j hj => small i (old i hi) j (old j hj))
    have extra := large a new
    have ov : (f a ∩ s.biUnion f).card ≤ s.card * k := by
      rw [inter_biUnion]
      apply le_trans card_biUnion_le
      calc
        _ ≤ ∑ _i ∈ s, k := by
          apply Finset.sum_le_sum
          intro i hi
          exact small a new i (old i hi) (fun e => fresh (e.symm ▸ hi))
        _ = _ := by simp
    have eq := card_union_add_card_inter (f a) (s.biUnion f)
    rw [card_insert_of_not_mem fresh, biUnion_insert, loss, Nat.succ_mul]
    omega

theorem eleven (hk : 0 < k) (ht : 42*k ≤ t) (pairs : Finset U)
    (size : pairs.card ≤ 384*k) (f : I → Finset U) (candidates : Finset I)
    (live : ∀ i ∈ candidates, f i ⊆ pairs)
    (large : ∀ i ∈ candidates, t ≤ (f i).card)
    (small : ∀ i ∈ candidates, ∀ j ∈ candidates, i ≠ j → (f i ∩ f j).card ≤ k) :
    candidates.card ≤ 11 := by
  by_contra bad
  obtain ⟨s,sub,h⟩ := le_card_iff_exists_subset_card.mp (by omega : 12 ≤ candidates.card)
  have cnt := cover (k := k) (t := t) f s
    (fun i hi => large i (sub hi)) (fun i hi j hj => small i (sub hi) j (sub hj))
  have union : s.biUnion f ⊆ pairs := biUnion_subset.mpr (fun i hi => live i (sub hi))
  have bound := card_le_card union
  have v : loss k 12 = 66*k := by
    simp only [loss]
    omega
  rw [h, v] at cnt
  omega

#print axioms eleven

end Matches
