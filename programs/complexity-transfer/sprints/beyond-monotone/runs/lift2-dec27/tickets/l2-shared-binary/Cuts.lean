import Mathlib.Data.Matrix.Rank
import Mathlib.Data.Finset.Powerset

/-! Pair the small shores at a defect, then bound the dimension of a
    partition into outer products, allowing zero terms for padding. -/
namespace BlockCuts
open Finset

variable {V : Type} [Fintype V] [DecidableEq V]
variable {K : Type} [Field K]

def flip (w : V) (S : Finset V) : Finset V := if w ∈ S then S.erase w else insert w S

theorem cancel (w : V) (k : ℕ) (a : Finset V → K)
    (sign : ∀ S : Finset V, w ∉ S → S.card < k → a (insert w S) = -a S) :
    (∑ S : Finset V with S.card ≤ k, a S) =
    ∑ S : Finset V with S.card = k ∧ w ∉ S, a S := by
  let A := (univ : Finset (Finset V)).filter fun S => S.card ≤ k
  let B := (univ : Finset (Finset V)).filter fun S => S.card = k ∧ w ∉ S
  have h : B ⊆ A := by
    intro S hS
    exact mem_filter.mpr ⟨mem_univ _, (mem_filter.mp hS).2.1.le⟩
  change (∑ S ∈ A, a S) = ∑ S ∈ B, a S
  rw [← sum_sdiff h]
  suffices (∑ S ∈ A \ B, a S) = 0 by rw [this, zero_add]
  have mem (S : Finset V) : S ∈ A \ B ↔ S.card ≤ k ∧ ¬ (S.card = k ∧ w ∉ S) := by
    simp [A, B]
  apply sum_involution (fun S _ => flip w S)
  · intro S hS
    rw [mem] at hS
    by_cases hw : w ∈ S
    · have hcard := card_erase_add_one hw
      have he := sign (S.erase w) (by simp) (by omega)
      rw [insert_erase hw] at he
      simp [flip, hw, he]
    · have hs : S.card < k := lt_of_le_of_ne hS.1 (fun e => hS.2 ⟨e, hw⟩)
      simp [flip, hw, sign S hw hs]
  · intro S _ _ he
    have hw : w ∈ flip w S ↔ w ∉ S := by by_cases h : w ∈ S <;> simp [flip, h]
    rw [he] at hw
    exact iff_not_self hw
  · intro S hS
    rw [mem] at hS ⊢
    by_cases hw : w ∈ S
    · have hcard := card_erase_add_one hw
      simp only [flip, if_pos hw]
      exact ⟨by omega, fun h' => by omega⟩
    · have hs : S.card < k := lt_of_le_of_ne hS.1 (fun e => hS.2 ⟨e, hw⟩)
      simpa [flip, hw] using (Nat.succ_le_of_lt hs)
  · intro S _
    by_cases hw : w ∈ S
    · simp [flip, hw, insert_erase hw]
    · simp [flip, hw]

variable {X Y Leaf Shore Pattern : Type} [Fintype X] [DecidableEq X] [Fintype Y]
  [Fintype Leaf] [Fintype Shore] [Fintype Pattern]

theorem partition (A : Matrix X Y K) (B : Matrix Y X K) (inv : A * B = 1)
    (l : X → Leaf → Shore → Pattern → K) (r : Y → Leaf → Shore → Pattern → K)
    (eqn : ∀ x y, A x y =
      ∑ i, ∑ s, ∑ t, l x i s t * r y i s t) :
    Fintype.card X ≤ Fintype.card Leaf * (Fintype.card Shore * Fintype.card Pattern) := by
  let M : Matrix X (Leaf × Shore × Pattern) K :=
    Matrix.of fun x u => l x u.1 u.2.1 u.2.2
  let N : Matrix (Leaf × Shore × Pattern) Y K :=
    Matrix.of fun u y => r y u.1 u.2.1 u.2.2
  have h : A = M * N := by
    ext x y
    rw [eqn]
    simp [Matrix.mul_apply, M, N, Fintype.sum_prod_type]
  have t := ((Matrix.rank_mul_le_left A B).trans
    (h ▸ (Matrix.rank_mul_le_left M N) : A.rank ≤ M.rank)).trans M.rank_le_card_width
  simpa only [inv, Matrix.rank_one, Fintype.card_prod] using t

#print axioms cancel
#print axioms partition
end BlockCuts
