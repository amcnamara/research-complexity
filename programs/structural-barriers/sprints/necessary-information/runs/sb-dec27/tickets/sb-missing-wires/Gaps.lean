import Offsets

/-! Adapt the dyadic comparisons of sb-layer-slack/Offsets.lean at
8c61a8bf3b4c2cc637095175e7dee7a7086d6813. Permit missing ranks at
both endpoints and a tradeoff between the number of address tests
and the number of uses of a left vertex. -/

namespace PartialRead
open Finset Slack

def levels (n k : ℕ) := Ico (n-k) n
def window (c a e : ℕ) := Ioc (a+5*2^e - 2^e/2^(6+c)) (a+5*2^e)
def gaps (H : Finset ℕ) (e : ℕ) := H ∪ H.image (fun u => u + 5*2^e)
def keep (c p : ℕ) (A H : Finset ℕ) (e : ℕ) :=
  band p e \ (gaps H e ∪ A.biUnion (fun a => window c a e))
def weight (n k c p : ℕ) (A H : Finset ℕ) (t : ℕ) :=
  ∑ e ∈ levels n k, if t ∈ keep c p A H e then 2^(n-e) else 0

lemma weight_eq {n k c p e t : ℕ} {A H : Finset ℕ}
    (he : e ∈ levels n k) (ht : t ∈ keep c p A H e) :
    weight n k c p A H t = 2^(n-e) := by
  unfold weight
  rw [sum_eq_single_of_mem e he, if_pos ht]
  intro f _ hf
  exact if_neg fun hs => hf (only_band (mem_sdiff.mp hs).1 (mem_sdiff.mp ht).1)

private lemma narrow (c e : ℕ) : 16 * (2^e/2^(6+c)) ≤ 2^e := by
  have h : 16 ≤ 2^(6+c) := Nat.pow_le_pow_right (by decide : 0 < 2)
    (show 4 ≤ 6+c by omega)
  exact (Nat.mul_le_mul_right _ h).trans (Nat.mul_div_le _ _)

private lemma interval {c p a e : ℕ} (h : (band p e ∩ window c a e).Nonempty) :
    a + 4*2^e > p ∧ 16*a + 47*2^e ≤ 16*p := by
  obtain ⟨t, h⟩ := h
  have h₁ := mem_Ioc.mp (mem_inter.mp h).1
  have h₂ := mem_Ioc.mp (mem_inter.mp h).2
  have := narrow c e
  omega

private lemma unique {c p a e f : ℕ} (he : (band p e ∩ window c a e).Nonempty)
    (hf : (band p f ∩ window c a f).Nonempty) : e = f := by
  have := interval he
  have := interval hf
  rcases lt_trichotomy e f with h|h|h
  · have := grow h
    omega
  · exact h
  have := grow h
  omega

lemma lost (n k c p a : ℕ) :
    ∑ e ∈ levels n k, 2^(6+c) * (band p e ∩ window c a e).card * 2^(n-e) ≤ 2^n := by
  by_cases h : ∃ e ∈ levels n k, (band p e ∩ window c a e).Nonempty
  · obtain ⟨e, he, hot⟩ := h
    rw [sum_eq_single_of_mem e he]
    · have le := card_le_card
        (show band p e ∩ window c a e ⊆ window c a e from inter_subset_right)
      have hn := narrow c e
      rw [show (window c a e).card = 2^e/2^(6+c) by rw [window, Nat.card_Ioc]; omega] at le
      have hpow := Nat.pow_sub_mul_pow 2 (show e ≤ n from (mem_Ico.mp he).2.le)
      rw [Nat.mul_comm _ (2^(n-e)), ← hpow]
      exact Nat.mul_le_mul_left _ ((Nat.mul_le_mul_left _ le).trans (Nat.mul_div_le _ _))
    intro f _ hf
    have hemp := not_nonempty_iff_eq_empty.mp (fun hh => hf (unique hh hot))
    simp [hemp]
  have z : ∀ e ∈ levels n k, (band p e ∩ window c a e) = ∅ :=
    fun e he => not_nonempty_iff_eq_empty.mp (fun hh => h ⟨e, he, hh⟩)
  rw [sum_eq_zero (fun e he => by simp [z e he])]
  exact Nat.zero_le _

private lemma retained (n k c p : ℕ) (A H : Finset ℕ) {e : ℕ} (he : e ∈ levels n k)
    (small : 32*H.card ≤ 2^(n-k)) :
    15 * 2^n ≤ 16 * ((keep c p A H e).card * 2^(n-e)) +
      16 * ∑ a ∈ A, (band p e ∩ window c a e).card * 2^(n-e) := by
  have cover : band p e ⊆ keep c p A H e ∪ gaps H e ∪
      A.biUnion (fun a => band p e ∩ window c a e) := by
    intro t ht
    by_cases h : t ∈ A.biUnion (fun a => window c a e)
    · obtain ⟨a, ha, h₁⟩ := mem_biUnion.mp h
      exact mem_union_right _ (mem_biUnion.mpr ⟨a, ha, mem_inter.mpr ⟨ht, h₁⟩⟩)
    by_cases g : t ∈ gaps H e
    · exact mem_union_left _ (mem_union_right _ g)
    exact mem_union_left _ (mem_union_left _ (mem_sdiff.mpr ⟨ht, fun hh =>
      (mem_union.mp hh).elim g h⟩))
  have sz : 2^e ≤ (keep c p A H e).card + (gaps H e).card +
      ∑ a ∈ A, (band p e ∩ window c a e).card := by
    rw [show 2^e = (band p e).card by rw [band, Nat.card_Ioc]; omega]
    exact (card_le_card cover).trans ((card_union_le _ _).trans
      (Nat.add_le_add (card_union_le _ _) card_biUnion_le))
  have gm : (gaps H e).card ≤ H.card + H.card :=
    (card_union_le _ _).trans (Nat.add_le_add_left card_image_le _)
  have st := small.trans (Nat.pow_le_pow_right (by decide) (mem_Ico.mp he).1)
  have calc₁ : 15 * 2^e ≤ 16 * ((keep c p A H e).card +
      ∑ a ∈ A, (band p e ∩ window c a e).card) := by omega
  have aux := Nat.mul_le_mul_right (2^(n-e)) calc₁
  have hpow := Nat.pow_sub_mul_pow 2 (show e ≤ n from (mem_Ico.mp he).2.le)
  rw [Nat.mul_assoc, Nat.mul_comm (2^e), hpow, Nat.mul_assoc, Nat.add_mul, Nat.mul_add,
      sum_mul] at aux
  exact aux

theorem earned (n k m c p T : ℕ) (A H : Finset ℕ) (ha : A.card ≤ 2*2^c*m)
    (small : 32*H.card ≤ 2^(n-k)) (hm : 32 ≤ m) (hk : k = m/2) (hkn : k ≤ n)
    (hc : p + 2*2^n ≤ T) :
    m * 2^n ≤ 4 * ∑ t ∈ range (T+1), weight n k c p A H t := by
  let fee := fun a e => (band p e ∩ window c a e).card * 2^(n-e)
  have total : ∑ t ∈ range (T+1), weight n k c p A H t =
      ∑ e ∈ levels n k, (keep c p A H e).card * 2^(n-e) := by
    unfold weight
    rw [sum_comm]
    refine sum_congr rfl fun e he => ?_
    have h : (range (T+1)).filter (fun t => t ∈ keep c p A H e) = keep c p A H e := by
      ext t
      rw [mem_filter]
      refine and_iff_right_of_imp fun ht => mem_range.mpr ?_
      have := (mem_Ioc.mp (mem_sdiff.mp ht).1).2
      have := Nat.pow_le_pow_right (by decide : 0 < 2) (mem_Ico.mp he).2.le
      omega
    rw [← sum_filter, h, sum_const, nsmul_eq_mul, Nat.cast_id]
  have aux := sum_le_sum (s := levels n k) fun _ he => retained n k c p A H he small
  rw [sum_const, nsmul_eq_mul, Nat.cast_id, sum_add_distrib, ← Finset.mul_sum,
    ← Finset.mul_sum, sum_comm (s := levels n k) (t := A), ← total,
    show (levels n k).card = k by rw [levels, Nat.card_Ico]; omega] at aux
  have tax : 2^(6+c) * (∑ a ∈ A, ∑ e ∈ levels n k, fee a e) ≤ A.card * 2^n := by
    have tmp := sum_le_sum (s := A) fun a _ => lost n k c p a
    simp only [fee, mul_sum, ← Nat.mul_assoc]
    simpa only [sum_const, nsmul_eq_mul, Nat.cast_id] using tmp
  have high := tax.trans (Nat.mul_le_mul_right (2^n) ha)
  rw [pow_add] at high
  have hi : 32 * (∑ a ∈ A, ∑ e ∈ levels n k, fee a e) ≤ m*2^n := by
    apply Nat.le_of_mul_le_mul_left _ (show 0 < 2*2^c by positivity)
    convert high using 1 <;> ring
  unfold fee at hi
  have lo := Nat.mul_le_mul_right (2^n) (show 6*m ≤ k*15 by omega)
  rw [Nat.mul_assoc, Nat.mul_assoc] at lo
  omega

#print axioms earned
end PartialRead
