import Mathlib.Algebra.BigOperators.Ring.Finset
import Contract
import Mathlib.Order.Interval.Finset.Nat
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

/-! Ranks, pivot offsets and integer weights, with unit 2^n.
At a fixed scale an address can spoil only a sixteenth of the offsets.
For a fixed pivot the same address cannot spoil two scales. -/

namespace Slack
open Finset

def band (p e : ℕ) := Ioc (p + 2^e) (p + 2*2^e)
def spoil (a e : ℕ) := Ioc (a+5*2^e - 2^e/16) (a+5*2^e)
def keep (p : ℕ) (A : Finset ℕ) (e : ℕ) :=
  band p e \ A.biUnion (fun a => spoil a e)
def levels (n : ℕ) := Ico (n/2) n
def tick (n p : ℕ) (A : Finset ℕ) (t : ℕ) :=
  ∑ e ∈ levels n, if t ∈ keep p A e then 2^(n-e) else 0

lemma grow {e f : ℕ} (h : e < f) : 2*2^e ≤ 2^f := by
  rw [Nat.mul_comm, ← pow_succ]
  exact Nat.pow_le_pow_right (by decide) h

lemma only_band {p e f t : ℕ} (ht : t ∈ band p e) (hs : t ∈ band p f) : e = f := by
  have := mem_Ioc.mp ht
  have := mem_Ioc.mp hs
  rcases lt_trichotomy e f with h|h|h
  · have := grow h
    omega
  · exact h
  have := grow h
  omega

lemma tick_eq {n p e t : ℕ} {A : Finset ℕ}
    (he : e ∈ levels n) (ht : t ∈ keep p A e) :
    tick n p A t = 2^(n-e) := by
  unfold tick
  rw [sum_eq_single_of_mem e he, if_pos ht]
  intro f _ hf
  exact if_neg (fun hs => hf (only_band (mem_sdiff.mp hs).1 (mem_sdiff.mp ht).1))

private lemma interval {p a e : ℕ} (h : (band p e ∩ spoil a e).Nonempty) :
    a + 4*2^e > p ∧ 16*a + 47*2^e ≤ 16*p := by
  obtain ⟨t, h⟩ := h
  have h₁ := mem_Ioc.mp (mem_inter.mp h).1
  have h₂ := mem_Ioc.mp (mem_inter.mp h).2
  omega

private lemma only_spoil {p a e f : ℕ} (he : (band p e ∩ spoil a e).Nonempty)
    (hf : (band p f ∩ spoil a f).Nonempty) : e = f := by
  have := interval he
  have := interval hf
  rcases lt_trichotomy e f with h|h|h
  · have := grow h
    omega
  · exact h
  have := grow h
  omega

lemma lost (n p a : ℕ) :
    ∑ e ∈ levels n, 16 * (band p e ∩ spoil a e).card * 2^(n-e) ≤ 2^n := by
  by_cases h : ∃ e ∈ levels n, (band p e ∩ spoil a e).Nonempty
  · obtain ⟨e, he, hot⟩ := h
    rw [sum_eq_single_of_mem e he]
    · have le := card_le_card (show band p e ∩ spoil a e ⊆ spoil a e from inter_subset_right)
      rw [show (spoil a e).card = 2^e/16 by rw [spoil, Nat.card_Ioc]; omega] at le
      have hpow := Nat.pow_sub_mul_pow 2 (show e ≤ n from (mem_Ico.mp he).2.le)
      rw [Nat.mul_comm _ (2^(n-e)), ← hpow]
      exact Nat.mul_le_mul_left _ (by omega)
    intro f _ hf
    have hemp := not_nonempty_iff_eq_empty.mp (fun hh => hf (only_spoil hh hot))
    simp [hemp]
  have z : ∀ e ∈ levels n, (band p e ∩ spoil a e) = ∅ :=
    fun e he => not_nonempty_iff_eq_empty.mp (fun hh => h ⟨e, he, hh⟩)
  rw [sum_eq_zero (fun e he => by simp [z e he])]
  exact Nat.zero_le _

private lemma kept (n p : ℕ) (A : Finset ℕ) {e : ℕ} (he : e ∈ levels n) :
    16 * 2^n ≤ 16 * ((keep p A e).card * 2^(n-e)) +
      ∑ a ∈ A, 16 * (band p e ∩ spoil a e).card * 2^(n-e) := by
  have cover : band p e ⊆ keep p A e ∪ A.biUnion (fun a => band p e ∩ spoil a e) := by
    intro t ht
    by_cases h : t ∈ A.biUnion (fun a => spoil a e)
    · obtain ⟨a, ha, h₁⟩ := mem_biUnion.mp h
      exact mem_union_right _ (mem_biUnion.mpr ⟨a, ha, mem_inter.mpr ⟨ht, h₁⟩⟩)
    exact mem_union_left _ (mem_sdiff.mpr ⟨ht,h⟩)
  have sz : 2^e ≤ (keep p A e).card + ∑ a ∈ A, (band p e ∩ spoil a e).card := by
    rw [show 2^e = (band p e).card by rw [band, Nat.card_Ioc]; omega]
    exact (card_le_card cover).trans ((card_union_le _ _).trans
      (Nat.add_le_add_left card_biUnion_le _))
  have hpow := Nat.pow_sub_mul_pow 2 (show e ≤ n from (mem_Ico.mp he).2.le)
  have aux := Nat.mul_le_mul_left 16 (Nat.mul_le_mul_left (2^(n-e)) sz)
  rw [hpow, Nat.mul_add, Nat.mul_add, Finset.mul_sum, Finset.mul_sum] at aux
  simpa only [Nat.mul_assoc, Nat.mul_comm, Nat.mul_left_comm] using aux

/-- Every pivot earns at least n/4 units, regardless of the address schedule. -/
theorem earned (n p T : ℕ) (A : Finset ℕ) (ha : A.card ≤ 2*n)
    (hc : p + 2*2^n ≤ T) :
    n * 2^n ≤ 4 * ∑ t ∈ range (T+1), tick n p A t := by
  have total : ∑ t ∈ range (T+1), tick n p A t =
      ∑ e ∈ levels n, (keep p A e).card * 2^(n-e) := by
    unfold tick
    rw [sum_comm]
    refine sum_congr rfl fun e he => ?_
    have h : (range (T+1)).filter (fun t => t ∈ keep p A e) = keep p A e := by
      ext t
      rw [mem_filter]
      refine and_iff_right_of_imp fun ht => mem_range.mpr ?_
      have := (mem_Ioc.mp (mem_sdiff.mp ht).1).2
      have := Nat.pow_le_pow_right (by decide : 0 < 2) (mem_Ico.mp he).2.le
      omega
    rw [← sum_filter, h, sum_const, nsmul_eq_mul, Nat.cast_id]
  have aux := sum_le_sum (s := levels n) fun _ he => kept n p A he
  rw [sum_const, nsmul_eq_mul, Nat.cast_id, sum_add_distrib, ← Finset.mul_sum,
      sum_comm (s := levels n) (t := A), ← total] at aux
  have tax := sum_le_sum (s := A) fun a _ => lost n p a
  rw [sum_const, nsmul_eq_mul, Nat.cast_id] at tax
  have low : 8*n*2^n ≤ (levels n).card * (16*2^n) := by
    rw [← Nat.mul_assoc]
    apply Nat.mul_le_mul_right
    rw [levels, Nat.card_Ico]
    omega
  have hi := Nat.mul_le_mul_right (2^n) ha
  rw [Nat.mul_assoc] at low hi
  omega

#print axioms lost
#print axioms earned
end Slack
