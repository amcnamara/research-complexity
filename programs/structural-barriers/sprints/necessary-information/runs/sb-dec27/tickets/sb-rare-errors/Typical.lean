import Assertion

/-! Remove all exceptional tables at once, keeping many acceptances. -/

namespace SoundScan
open Finset
open scoped Classical
noncomputable section
variable {I : Type} [DecidableEq I] [Fintype I]

theorem choose (yes : (I → Bool) → Finset I) (E : Finset (I → Bool))
    (avg : Fintype.card I * Fintype.card (I → Bool) ≤ 3 * ∑ x, (yes x).card)
    (small : 16 * E.card < Fintype.card (I → Bool)) :
    ∃ x ∉ E, Fintype.card I ≤ 4 * (yes x).card := by
  by_contra! few
  have pos : 0 < Fintype.card I := by
    by_contra! zero
    have sub : univ ⊆ E := by
      intro x _
      by_contra no
      have := few x no
      omega
    have := card_le_card sub
    rw [card_univ] at this
    omega
  have one (x) : 4*(yes x).card ≤ Fintype.card I + (if x ∈ E then 4*Fintype.card I else 0) := by
    split
    · have := card_le_univ (yes x); omega
    rename_i no
    exact (few x no).le.trans (by omega)
  have bound := sum_le_sum (s := univ) fun i _ => one i
  rw [← Finset.mul_sum,sum_add_distrib,← sum_filter,
    show univ.filter (fun x => x ∈ E) = E by ext; simp,
    sum_const,sum_const,nsmul_eq_mul,nsmul_eq_mul,card_univ,Nat.cast_id,Nat.cast_id] at bound
  linarith only [bound,avg,Nat.mul_lt_mul_of_pos_left small pos,Nat.zero_le (E.card*Fintype.card I)]

def failures (M : Finset (Assertion I)) (d n : ℕ) := Assertion.failures M (d+6*n)

theorem fraction {M : Finset (Assertion I)} {d n K : ℕ} (h : M.card ≤ K*2^d) :
    (failures M d n).card * 2^(6*n) ≤ K * Fintype.card (I → Bool) := by
  have bound := (Assertion.many M (d+6*n)).trans (Nat.mul_le_mul_right _ h)
  rw [pow_add] at bound
  apply Nat.le_of_mul_le_mul_right _ (Nat.two_pow_pos d)
  unfold failures
  convert bound using 1 <;> ring

theorem typical {N B n : ℕ} (yes : (I → Bool) → Finset I)
    (D R : Finset (Assertion I)) (hd : D.card ≤ N*2^B) (hr : R.card ≤ N*N)
    (avg : Fintype.card I * Fintype.card (I → Bool) ≤ 3 * ∑ x, (yes x).card)
    (rare : 16*(N+N*N) < 2^(6*n)) :
    ∃ x, x ∉ failures D B n ∧ x ∉ failures R 0 n ∧ Fintype.card I ≤ 4 * (yes x).card := by
  let E := failures D B n ∪ failures R 0 n
  have cap : E.card * 2^(6*n) ≤ (N+N*N) * Fintype.card (I → Bool) := by
    apply le_trans (Nat.mul_le_mul_right _ (card_union_le _ _))
    rw [add_mul,add_mul]
    exact Nat.add_le_add (fraction hd) (fraction (by simpa using hr))
  have small : 16*E.card < Fintype.card (I → Bool) := by
    apply lt_of_mul_lt_mul_right _ (Nat.zero_le (2^(6*n)))
    have le := (Nat.mul_le_mul_left 16 cap)
    rw [← mul_assoc,← mul_assoc] at le
    exact le.trans_lt ((Nat.mul_lt_mul_of_pos_right rare Fintype.card_pos).trans_eq (mul_comm _ _))
  obtain ⟨x,hx,out⟩ := choose yes E avg small
  exact ⟨x,fun h => hx (mem_union_left _ h),fun h => hx (mem_union_right _ h),out⟩

#print axioms typical
end
end SoundScan
