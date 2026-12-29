import Mathlib.Combinatorics.SetFamily.Shatter
import Mathlib.Data.Finset.SymmDiff
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset

/- A column contains one point of each bin. A Boolean labelling of the bins
   is encoded by the subset of bins labelled one. -/
open Finset
open scoped symmDiff

namespace Probe
variable {I : Type} [Fintype I] [DecidableEq I]

def ball (I : Type) [Fintype I] [DecidableEq I] (d : ℕ) : Finset (Finset I) :=
  univ.filter fun u => u.card ≤ d

theorem column (d : ℕ) (a : Finset I → Finset I)
    (vc : (univ.image a).vcDim ≤ d)
    (volume : 2 * ((ball I d).card * (ball I d).card) ≤ Fintype.card (Finset I)) :
    Fintype.card (Finset I) * d ≤ 2 * ∑ u, (u ∆ a u).card := by
  let small := ball I d
  let near := univ.filter fun u => (u ∆ a u).card ≤ d
  let far := univ.filter fun u => ¬ (u ∆ a u).card ≤ d
  have image_le : (univ.image a).card ≤ small.card := by
    apply (card_le_card_shatterer _).trans
    apply card_le_card
    intro u hu
    exact mem_filter.mpr ⟨mem_univ _, (mem_shatterer.mp hu).card_le_vcDim.trans vc⟩
  have hnear : near.card ≤ (univ.image a ×ˢ small).card := by
    apply card_le_card_of_injOn (fun u => (a u, u ∆ a u))
    · intro u hu
      exact mem_product.mpr ⟨mem_image_of_mem _ (mem_univ u),
        mem_filter.mpr ⟨mem_univ _, (mem_filter.mp hu).2⟩⟩
    · intro u _ v _ huv
      have h : a u = a v ∧ u ∆ a u = v ∆ a v := Prod.mk.inj huv
      exact symmDiff_left_inj.mp (h.1 ▸ h.2 : u ∆ a v = v ∆ a v)
  rw [card_product] at hnear
  have h := (Nat.mul_le_mul_left 2 (hnear.trans
    (Nat.mul_le_mul_right small.card image_le))).trans volume
  have hall : near.card + far.card = Fintype.card (Finset I) := by
    unfold near far
    rw [filter_card_add_filter_neg_card_eq_card, card_univ]
  have hfar : Fintype.card (Finset I) ≤ 2 * far.card := by omega
  have total : far.card * d ≤ ∑ u, (u ∆ a u).card := by
    calc
      _ = ∑ _u ∈ far, d := by simp
      _ ≤ ∑ u ∈ far, (u ∆ a u).card := by
        exact sum_le_sum fun u hu => (lt_of_not_ge (mem_filter.mp hu).2).le
      _ ≤ _ := sum_le_sum_of_subset (subset_univ _)
  apply (Nat.mul_le_mul_right d hfar).trans
  rw [Nat.mul_assoc]
  exact Nat.mul_le_mul_left 2 total

-- One and the same bin labelling must work across all columns.
theorem common {J : Type} [Fintype J] (d : ℕ) (a : J → Finset I → Finset I)
    (vc : ∀ j, (univ.image (a j)).vcDim ≤ d)
    (volume : 2 * ((ball I d).card * (ball I d).card) ≤ Fintype.card (Finset I)) :
    ∃ u : Finset I, Fintype.card J * d ≤ 2 * ∑ j, (u ∆ a j u).card := by
  by_contra! h
  have low := sum_le_sum (s := univ) (fun j _ => column d (a j) (vc j) volume)
  have high := sum_lt_sum_of_nonempty (univ_nonempty (α := Finset I))
    (fun u _ => h u)
  simp only [sum_const, card_univ, Nat.nsmul_eq_mul, ← mul_sum] at high low
  rw [sum_comm] at low
  rw [mul_left_comm (Fintype.card J)] at low
  exact (not_lt_of_ge low) high

theorem volume {d : ℕ} (hd : 0 < d) (size : Fintype.card I = 16*d) :
    2 * ((ball I d).card * (ball I d).card) ≤ Fintype.card (Finset I) := by
  have expand : (∑ u : Finset I, 16 ^ (Fintype.card I - u.card)) =
      (17 : ℕ) ^ Fintype.card I := by
    have h := Fintype.prod_add (fun _ : I => (1 : ℕ)) (fun _ => 16)
    simpa [Finset.card_compl] using h.symm
  have bound : (ball I d).card * 16 ^ (15*d) ≤ 17 ^ (16*d) := by
    calc
      _ = ∑ _u ∈ ball I d, 16 ^ (15*d) := by simp
      _ ≤ ∑ u ∈ ball I d, 16 ^ (Fintype.card I - u.card) := by
        apply sum_le_sum
        intro u hu
        apply Nat.pow_le_pow_right (by decide : 0 < 16)
        have := (mem_filter.mp hu).2
        omega
      _ ≤ ∑ u : Finset I, 16 ^ (Fintype.card I - u.card) :=
        sum_le_sum_of_subset (subset_univ _)
      _ = _ := by rw [expand, size]
  have vol : (ball I d).card ≤ 2 ^ (6*d) := by
    apply Nat.le_of_mul_le_mul_right _ (by exact Nat.pow_pos (n := 15*d) (by decide : 0 < 16))
    apply bound.trans
    rw [pow_mul, pow_mul, pow_mul, ← mul_pow]
    exact Nat.pow_le_pow_left (by decide) _
  rw [Fintype.card_finset, size]
  apply (Nat.mul_le_mul_left 2 (Nat.mul_le_mul vol vol)).trans
  rw [← pow_add, ← pow_succ']
  exact Nat.pow_le_pow_right (by decide) (by omega)

theorem probe {J : Type} [Fintype J] {d : ℕ}
    (hd : 0 < d) (size : Fintype.card I = 16*d) (a : J → Finset I → Finset I)
    (vc : ∀ j, (univ.image (a j)).vcDim ≤ d) :
    ∃ u : Finset I, Fintype.card J * Fintype.card I ≤
      32 * ∑ j, (u ∆ a j u).card := by
  obtain ⟨u, hu⟩ := common d a vc (volume hd size)
  refine ⟨u, ?_⟩
  rw [size, mul_left_comm]
  exact Nat.mul_le_mul_left 16 hu |>.trans (by rw [← mul_assoc]; exact le_rfl)

#print axioms column
#print axioms common
#print axioms volume
#print axioms probe
end Probe
