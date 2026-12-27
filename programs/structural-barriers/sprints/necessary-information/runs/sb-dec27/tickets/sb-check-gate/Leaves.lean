import Mathlib.Data.Finset.Max
import Mathlib.Data.Finset.Card
import Mathlib.Data.Fintype.Basic
import Mathlib.Tactic.Ring

open Finset

/-! Partition an arbitrary message class by maximizing a weighted count.
Here H is the number of arrays, P is the inverse density threshold, and
the labels include both a form and the value of its projection. A weight
c corresponds to fibers of size at most H / c². -/

namespace GateCheck
variable {X I : Type} [DecidableEq X]

def Good (cell : I → Finset X) (c : I → ℕ) (H P : ℕ) (A : Finset X) (i : I) : Prop :=
  A.Nonempty ∧ A ⊆ cell i ∧ c i ≤ P ∧ H ≤ P * (c i * A.card) ∧
    ∀ j r, c j = c i * r → r * (A ∩ cell j).card ≤ A.card

/-- Each step removes exactly the selected leaf. The final remainder is small. -/
inductive Peels (cell : I → Finset X) (c : I → ℕ) (H P : ℕ) : Finset X → Prop
  | stop (S : Finset X) (h : P * S.card < H) : Peels cell c H P S
  | step (S A : Finset X) (i : I) (sub : A ⊆ S) (valid : Good cell c H P A i)
      (tail : Peels cell c H P (S \ A)) : Peels cell c H P S

theorem partition [Fintype X] [Fintype I] (cell : I → Finset X) (c : I → ℕ)
    (H P : ℕ) (pos : 0 < H) (base : ∃ i, cell i = univ ∧ c i = 1)
    (cap : ∀ i, c i * (c i * (cell i).card) ≤ H)
    (S : Finset X) : Peels cell c H P S := by
  induction S using Finset.strongInductionOn with
  | _ S ih =>
    by_cases h : P * S.card < H
    · exact Peels.stop S h
    obtain ⟨i₀, all, one⟩ := base
    let score (i : I) := c i * (S ∩ cell i).card
    obtain ⟨i, _, best⟩ := univ.exists_max_image score ⟨i₀, mem_univ _⟩
    have large : H ≤ P * score i := by
      have b := best i₀ (mem_univ _)
      have b' : S.card ≤ score i := by simpa [score, all, one] using b
      exact (le_of_not_gt h).trans (Nat.mul_le_mul_left P b')
    have live : 0 < score i := Nat.pos_of_mul_pos_left (pos.trans_le large)
    let A := S ∩ cell i
    have sub : A ⊆ S := inter_subset_left
    have ne : A.Nonempty := card_pos.mp (Nat.pos_of_mul_pos_left live)
    refine Peels.step S A i sub ⟨ne, inter_subset_right, ?_, large, ?_⟩
      (ih _ (sdiff_ssubset sub ne))
    · have bound : c i * score i ≤ H :=
        (Nat.mul_le_mul_left _ (Nat.mul_le_mul_left _ (card_le_card
          (show A ⊆ cell i from inter_subset_right)))).trans (cap i)
      exact Nat.le_of_mul_le_mul_right (bound.trans large) live
    · intro j r mult
      apply Nat.le_of_mul_le_mul_left _ (show 0 < c i from Nat.pos_of_mul_pos_right live)
      rw [← Nat.mul_assoc, ← mult]
      have smaller : A ∩ cell j ⊆ S ∩ cell j :=
        subset_inter (inter_subset_left.trans sub) inter_subset_right
      exact (Nat.mul_le_mul_left (c j) (card_le_card smaller)).trans
        (best j (mem_univ _))

#print axioms partition
end GateCheck
