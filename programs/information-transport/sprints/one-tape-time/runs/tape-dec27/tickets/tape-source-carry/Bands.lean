import Capacity
import Mathlib.Order.Interval.Finset.Nat
import Mathlib.Tactic.Ring

/-!
Width includes the independent coin buffer. Window dependence is
specified in terms of starts of proposals, before any are discarded.
-/
namespace CarryCrowd
open Finset

theorem starts {A z D L : ℕ} (hD : 0 < D) (scale : A = L*D)
    (S : Finset ℕ) (atStart : ∀ i ∈ S, z*A ≤ i ∧ i < (z+1)*A ∧ D ∣ i+1) :
    S.card ≤ L := by
  have count : (Ioc (z*L) ((z+1)*L)).card = L := by
    rw [Nat.card_Ioc,add_mul,one_mul]
    omega
  apply le_trans _ count.le
  apply card_le_card_of_injOn (fun i => (i+1)/D)
  · intro i hi
    obtain ⟨lo,high,dv⟩ := atStart i hi
    rw [mem_Ioc]
    have eq := Nat.div_mul_cancel dv
    rw [scale] at lo high
    constructor
    · exact (Nat.mul_lt_mul_right hD).mp (by linarith only [lo,eq])
    · exact Nat.le_of_mul_le_mul_right (by linarith only [high,eq]) hD
  intro i hi j hj eq
  have f := Nat.div_mul_cancel (atStart i hi).2.2
  have g := Nat.div_mul_cancel (atStart j hj).2.2
  change (i+1)/D = (j+1)/D at eq
  rw [eq] at f
  omega

def usesStart (A z b : ℕ) :=
  ∃ i, z*A ≤ i ∧ i < (z+1)*A ∧ b ≤ i ∧ i < b+A

theorem separate {A z w b : ℕ} (diff : z < w) (par : z%2 = w%2)
    (here : usesStart A z b) (there : usesStart A w b) : False := by
  obtain ⟨i,_,u,v,_⟩ := here
  obtain ⟨j,l,_,_,h⟩ := there
  have step := Nat.mul_le_mul_right A (show z+2 ≤ w by omega)
  linarith

theorem slotSize {n p w : ℕ} (hn : 0 < n) (hp : 0 < p) (lo : 2 ≤ w)
    (hi : w ≤ 2*p) (pow : 4096*n*p ≤ 2^w) :
    1+64*n*w ≤ 2^(w-2) := by
  have expand : 2^w = 2^(w-2) * (2:ℕ)^2 := by
    rw [← pow_add,Nat.sub_add_cancel lo]
  have aux := Nat.mul_le_mul_left n hi
  have h : 0 < n*p := Nat.mul_pos hn hp
  linarith only [expand,aux,h,pow]

theorem buffer {n d w p J u b : ℕ} (hd : d < n) (hp : 0 < p)
    (large : 4*p^2 ≤ d) (lo : 2 ≤ w) (hi : w ≤ 2*p) (buf : u ≤ 2*p)
    (cover : d ≤ J*w) (ceiling : J*w ≤ d+w) (alphabet : b ≤ 2^(w-2)) :
    2^u*b^J+1 ≤ 2^n := by
  have many : 2*p ≤ J := by
    apply Nat.le_of_mul_le_mul_right _ hp
    linarith only [large,cover,Nat.mul_le_mul_left J hi]
  have eq : J*(w-2)+2*J = J*w := by
    rw [mul_comm 2,← mul_add,Nat.sub_add_cancel lo]
  have spare : u+(w-2)*J < n := by rw [mul_comm (w-2)]; omega
  apply Nat.lt_of_le_of_lt (Nat.mul_le_mul_left _ (Nat.pow_le_pow_left alphabet J))
  rw [← pow_mul,← pow_add]
  exact Nat.pow_lt_pow_right (by decide) spare

end CarryCrowd
#print axioms CarryCrowd.starts
#print axioms CarryCrowd.separate
#print axioms CarryCrowd.slotSize
#print axioms CarryCrowd.buffer
