import Linear
import Limit

/-! Both directions on the very same graph model as the digit upper bound.
Along any sequence with n tending to infinity, use eventual inequalities
with arbitrary fixed natural constants on each side. -/
namespace Threshold
open Revisit

def Fits (n k C : ℕ) : Prop :=
  ∃ (G : Type) (_inst : Fintype G) (P : Graph G),
    Admissible n k P ∧ Fintype.card G ≤ C*2^n

lemma fitsOfBudget {n k A : ℕ} (large : A < n) (enough : n ≤ A*k) :
    Fits n k (2*(3*A)+11) := by
  have two : 2 ≤ k := by
    by_contra! low
    have h := Nat.mul_le_mul_left A (show k ≤ 1 by omega)
    omega
  let d := k/2
  have pos : 0 < d := by unfold d; omega
  obtain ⟨G,inst,P,hp,cost⟩ := exists_graph n d k pos (by unfold d; omega)
  have le : n ≤ 3*A*d := by
    have p := Nat.mul_le_mul_left A (show k ≤ 3*d by unfold d; omega)
    rw [← Nat.mul_assoc,Nat.mul_comm A 3] at p
    exact enough.trans p
  have count : (n+d-1)/d ≤ 3*A := by
    have q := Nat.div_mul_le_self (n+d-1) d
    by_contra! more
    have high := Nat.mul_le_mul_right d (show 3*A+1 ≤ (n+d-1)/d by omega)
    rw [Nat.add_mul,one_mul] at high
    omega
  refine ⟨G,inst,P,hp,?_⟩
  exact ((Nat.le_add_right _ _).trans cost).trans
    (Nat.mul_le_mul_right _ (by omega))

def factor (C : ℕ) := 64 * 4^(2*C)

theorem budgetOfFits {n k C : ℕ} (ok : Fits n k C) (big : 2^(4*factor C + 8) ≤ n) :
    n ≤ (2*factor C)*k := by
  obtain ⟨G,inst,P,valid,cost⟩ := ok
  have hn : 0 < n := (Nat.two_pow_pos _).trans_le big
  have bound : n < factor C * (k + ceiling n + 2) := by
    by_contra! space
    have b := (Encoding.model hn P valid).linear Encoding.addrSize Encoding.cellSize
      (ceiling_spec n) (m := 2*C+1) (by omega) (by
        rw [Nat.add_sub_cancel]
        unfold factor at space
        unfold Gap.digit
        convert space using 1
        ring)
    rw [Nat.add_mul,one_mul,Nat.mul_assoc] at b
    have := Nat.two_pow_pos n
    omega
  have low := (Nat.pow_le_pow_iff_right (by decide : 1 < 2)).mp (big.trans (ceiling_spec n))
  have sq := square n (by omega)
  have lower := Nat.mul_le_mul_right (ceiling n) (show 4*factor C ≤ ceiling n by omega)
  have twice := Nat.mul_le_mul_left (factor C) (show 2 ≤ ceiling n by omega)
  rw [Nat.mul_assoc] at lower ⊢
  rw [Nat.mul_add,Nat.mul_add] at bound
  omega

theorem linearThreshold {n k : ℕ → ℕ} (hn : Grows n) :
    (∃ C i, ∀ j ≥ i, Fits (n j) (k j) C) ↔ (∃ A i, ∀ j ≥ i, n j ≤ A*k j) := by
  constructor
  · rintro ⟨C,i,ok⟩
    obtain ⟨a,large⟩ := hn (2^(4*factor C+8))
    exact ⟨2*factor C,max i a,fun j hj => budgetOfFits (ok j (by omega)) (large j (by omega))⟩
  rintro ⟨A,i,ok⟩
  obtain ⟨a,large⟩ := hn (A+1)
  exact ⟨2*(3*A)+11,max i a,fun j hj => fitsOfBudget (large j (by omega)) (ok j (by omega))⟩

#check linearThreshold
#print axioms linearThreshold
end Threshold
