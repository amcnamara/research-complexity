import Mathlib.Algebra.Order.Chebyshev
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! The private set of a candidate is partitioned by the masks seen so
    far. Count ordered pairs here. Every unordered count is half this. -/
namespace RandomClock
open Finset

def pairs (x : Nat) := x*(x-1)

theorem pairId (x : Nat) : x^2 = pairs x + x := by
  unfold pairs
  cases x with
  | zero => decide
  | succ x =>
    simp only [Nat.succ_sub_one]
    ring

theorem afterSplit (x y : Nat) :
    pairs (x+y) ≤ 2*(pairs x+pairs y)+(x+y) := by
  have base : 2*x*y ≤ x^2 + y^2 := by
    rcases le_total x y with h | h
    · obtain ⟨d,rfl⟩ := Nat.exists_eq_add_of_le h
      nlinarith
    · obtain ⟨d,rfl⟩ := Nat.exists_eq_add_of_le h
      nlinarith
  nlinarith [pairId (x+y), pairId x, pairId y]

/-- At least one third of all matching distinct pairs remain matched.
    Empty classes are permitted. -/
theorem retain {ι : Type} (s : Finset ι) (x y : ι → Nat) (J : Nat)
    (total : ∑ i ∈ s, (x i+y i) = J)
    (room : 4*s.card ≤ J) (pos : 0 < J) :
    3*J ≤ ∑ i ∈ s, pairs (x i+y i) ∧
    (∑ i ∈ s, pairs (x i+y i)) ≤ 3*∑ i ∈ s, (pairs (x i)+pairs (y i)) := by
  have cs : (∑ i ∈ s, (x i+y i))^2 ≤ s.card*∑ i ∈ s, (x i+y i)^2 :=
    sq_sum_le_card_mul_sum_sq
  have squares : (∑ i ∈ s, (x i+y i)^2) =
      (∑ i ∈ s, pairs (x i+y i)) + J := by
    simp_rw [pairId, sum_add_distrib (f := fun i => pairs (x i+y i)),total]
  rw [total,squares] at cs
  have abundance : 3*J ≤ ∑ i ∈ s, pairs (x i+y i) := by
    let p := ∑ i ∈ s, pairs (x i+y i)
    change J^2 ≤ s.card*(p+J) at cs
    have step : J*(4*J) ≤ J*(p+J) := calc
      _ = 4*J^2 := by ring
      _ ≤ 4*(s.card*(p+J)) := Nat.mul_le_mul_left _ cs
      _ = 4*s.card*(p+J) := by ring
      _ ≤ J*(p+J) := Nat.mul_le_mul_right _ room
    have le := Nat.le_of_mul_le_mul_left step pos
    change 3*J ≤ p
    omega
  have bound := sum_le_sum (s := s) (f := fun i => pairs (x i+y i))
    (g := fun i => 2*(pairs (x i)+pairs (y i))+(x i+y i))
    (fun i _ => afterSplit (x i) (y i))
  rw [sum_add_distrib,← mul_sum,total] at bound
  dsimp only at bound
  exact ⟨abundance,by omega⟩

/-- More than twice as many surviving candidates as possible columns
    gives a live position and two different spares. -/
theorem triple {α β : Type} [DecidableEq α] [DecidableEq β]
    (s : Finset α) (b : Finset β) (col : α → β)
    (large : 2*b.card < s.card) (mem : ∀ i ∈ s, col i ∈ b) :
    ∃ i ∈ s, ∃ j ∈ s, ∃ h ∈ s,
      i ≠ j ∧ i ≠ h ∧ j ≠ h ∧ col i = col j ∧ col j = col h := by
  by_contra no
  apply Nat.not_le_of_lt large
  refine card_le_mul_card_image_of_maps_to mem 2 ?_
  intro z _
  let A := s.filter fun i => col i = z
  by_contra tooMany
  have big : 2 < A.card := Nat.lt_of_not_ge tooMany
  obtain ⟨i,hi⟩ := card_pos.mp (show 0 < A.card by omega)
  have hi' := card_erase_of_mem hi
  obtain ⟨j,hj⟩ := card_pos.mp (show 0 < (A.erase i).card by omega)
  have hj' := card_erase_of_mem hj
  obtain ⟨h,hh⟩ := card_pos.mp (show 0 < ((A.erase i).erase j).card by omega)
  obtain ⟨ji,jA⟩ := mem_erase.mp hj
  obtain ⟨hj,rest⟩ := mem_erase.mp hh
  obtain ⟨hNe,hA⟩ := mem_erase.mp rest
  obtain ⟨mi,ei⟩ := mem_filter.mp hi
  obtain ⟨mj,ej⟩ := mem_filter.mp jA
  obtain ⟨mh,eh⟩ := mem_filter.mp hA
  exact no ⟨i,mi,j,mj,h,mh,ji.symm,hNe.symm,hj.symm,ei.trans ej.symm,ej.trans eh.symm⟩

#print axioms retain
#print axioms triple
end RandomClock
