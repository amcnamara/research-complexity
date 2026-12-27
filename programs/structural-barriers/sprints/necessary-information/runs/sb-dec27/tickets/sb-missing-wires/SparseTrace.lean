import Direct

/-! One seed, one fixed table. Ranks count the union of previous wires.
Only ranks outside H need witnesses. A is the list of addresses that
can spoil a comparison not paid directly. Adapted from sb-layer-slack/
Volume.lean at 8c61a8bf3b4c2cc637095175e7dee7a7086d6813. -/

namespace PartialRead
open Finset
variable {I V : Type} [DecidableEq I] [DecidableEq V] [Fintype V]
variable {n k m c L : ℕ} {G : Finset I}

structure SparseTrace (n k m c L : ℕ) (G : Finset I) (V : Type) where
  root : V
  stop : V
  rank : V → ℕ
  lag : V → ℕ
  read : V → Finset I
  visit : I → ℕ → V
  p : I → ℕ
  H : I → Finset ℕ
  A : I → Finset ℕ
  D : V → Finset I
  start : ∀ i ∈ G, visit i 0 = root ∧ 0 ∉ H i
  ranked : ∀ i ∈ G, ∀ t ≤ L, t ∉ H i → rank (visit i t) = t
  beyond : ∀ i ∈ G, ∀ t, L < t → visit i t = stop
  progress : ∀ i ∈ G, ∀ s t, s ≤ t → s ∉ H i → t ∉ H i →
    read (visit i s) ⊆ read (visit i t) ∧
    (read (visit i t) \ read (visit i s)).card ≤ t-s
  seen : ∀ i ∈ G, ∀ t, t ∉ H i → (i ∈ read (visit i t) ↔ p i < t)
  range : ∀ i ∈ G, p i < L
  holes : ∀ i ∈ G, 32*(H i).card ≤ 2^(n-k)
  few : ∀ i ∈ G, (A i).card ≤ 2*2^c*m
  capacity : ∀ v, (D v).card ≤ 2^(n-k)
  next : ∀ i ∈ G, ∀ s, s ∉ H i → 2^(n-k) ≤ p i → s+2^(n-k) ≤ p i →
    i ∈ D (visit i s) ∨ (s + lag (visit i s) ∈ A i ∧ s + lag (visit i s) ≤ p i)

namespace SparseTrace
variable (P : SparseTrace n k m c L G V)

def U (t : ℕ) := endpoints n k c P.rank P.lag P.root P.stop t
def w (t : ℕ) (i : I) := weight n k c (P.p i) (P.A i) (P.H i) t
def pay (t : ℕ) (i : I) := bill n k P.rank P.D i t

theorem right (t : ℕ) (i : I) (hi : i ∈ G) (ht : t ∉ P.H i) : P.visit i t ∈ P.U t := by
  by_cases h : t ≤ L
  · exact mem_insert_of_mem (mem_insert_of_mem (mem_filter.mpr
      ⟨mem_univ _, mem_insert.mpr (Or.inl (P.ranked i hi t h ht).symm)⟩))
  rw [P.beyond i hi t (by omega)]
  exact mem_insert_of_mem (mem_insert_self _ _)

theorem left (hc : 6+c ≤ n-k) (i : I) (hi : i ∈ G) (e t : ℕ) (he : e ∈ levels n k)
    (ht : t ∈ keep c (P.p i) (P.A i) (P.H i) e)
    (unpaid : P.pay t i < 2^(n-e)) :
    ∃ s ≤ P.p i, s ∉ P.H i ∧ t ≤ s + 6*2^e ∧ P.visit i s ∈ P.U t := by
  have bounds := mem_Ioc.mp (mem_sdiff.mp ht).1
  have no := (mem_sdiff.mp ht).2
  by_cases h : P.p i < 4*2^e
  · refine ⟨0, Nat.zero_le _, (P.start i hi).2, by omega, ?_⟩
    rw [(P.start i hi).1]
    exact mem_insert_self _ _
  let s := t - 5*2^e
  have hs : t = s + 5*2^e := by unfold s; omega
  have ok : s ∉ P.H i := fun bad => no
    (mem_union_left _ (mem_union_right _ (mem_image.mpr ⟨s,bad,hs.symm⟩)))
  have le := (mem_Ico.mp he).1
  have hd := Nat.pow_le_pow_right (by decide : 0 < 2) le
  have hr := P.ranked i hi s (by have := P.range i hi; omega) ok
  rcases P.next i hi s ok (by omega) (by omega) with directHit | ⟨hit, close⟩
  · have enough := charge n k P.rank P.D i (P.visit i s) directHit e he
    rw [hr, ← hs] at enough
    exact False.elim ((not_le.mpr unpaid) enough)
  have avoid : t ∉ window c (s + P.lag (P.visit i s)) e := fun bad => no
    (mem_union_right _ (mem_biUnion.mpr ⟨_, hit, bad⟩))
  rw [window, mem_Ioc] at avoid
  have div : 2^e/2^(6+c) ≤ P.lag (P.visit i s) := by omega
  have ratio : 2^e ≤ 2^(6+c)*P.lag (P.visit i s) := by
    have l := Nat.mul_le_mul_left (2^(6+c)) div
    rw [Nat.mul_div_cancel' (pow_dvd_pow 2 (hc.trans le))] at l
    exact l
  have vr : e ∈ viable n k c (P.lag (P.visit i s)) := mem_filter.mpr ⟨he, ratio, by omega⟩
  refine ⟨s, by omega, ok, by omega, mem_insert_of_mem (mem_insert_of_mem
    (mem_filter.mpr ⟨mem_univ _, mem_insert.mpr (Or.inr ?_)⟩))⟩
  exact mem_image.mpr ⟨e, vr, by rw [hr, ← hs]⟩

theorem row (hc : 6+c ≤ n-k) (t : ℕ) :
    ∑ i ∈ G, P.w t i ≤ (P.U t).card * (6*2^n) + ∑ i ∈ G, P.pay t i := by
  let J := G.filter (fun i => P.pay t i < P.w t i)
  have bound : ∑ i ∈ J, P.w t i ≤ (P.U t).card * (6*2^n) := by
    refine Slack.contract J (P.U t) P.read (P.w t) (6*2^n) ?_
    intro i hi
    obtain ⟨hG, low⟩ := mem_filter.mp hi
    have hx : ∃ e ∈ levels n k, t ∈ keep c (P.p i) (P.A i) (P.H i) e := by
      by_contra! bad
      have zero : P.w t i = 0 := sum_eq_zero fun e he => if_neg (bad e he)
      omega
    obtain ⟨e, he, ht⟩ := hx
    have hw : P.w t i = 2^(n-e) := weight_eq he ht
    rw [hw] at low
    obtain ⟨s, hs, ok, hst, huv⟩ := P.left hc i hG e t he ht low
    have hpt := mem_Ioc.mp (mem_sdiff.mp ht).1
    have valid : t ∉ P.H i := fun bad =>
      (mem_sdiff.mp ht).2 (mem_union_left _ (mem_union_left _ bad))
    obtain ⟨inc, card⟩ := P.progress i hG s t (by omega) ok valid
    refine ⟨_, huv, _, P.right t i hG valid, (P.seen i hG s ok).not.mpr (by omega),
      (P.seen i hG t valid).mpr (by omega), P.read (P.visit i t) \ P.read (P.visit i s), ?_, ?_⟩
    · rw [hw]
      refine (Nat.mul_le_mul_right _ (card.trans (show t-s ≤ 6*2^e by omega))).trans ?_
      rw [Nat.mul_assoc, Nat.mul_comm (2^e), Nat.pow_sub_mul_pow 2 (mem_Ico.mp he).2.le]
    intro j _ hj
    exact ⟨fun h => inc h, fun h => by
      by_contra h'
      exact hj (mem_sdiff.mpr ⟨h, h'⟩)⟩
  refine le_trans ?_ (Nat.add_le_add_right bound (∑ i ∈ G, P.pay t i))
  unfold J
  rw [sum_filter, ← sum_add_distrib]
  refine sum_le_sum fun i _ => ?_
  split <;> omega

include P in
theorem volume (hc : 6+c ≤ n-k) (hm : 32 ≤ m) (hk : k = m/2) (hkn : k ≤ n)
    (hlen : L+1 ≤ 2*Fintype.card V) (fill : 2^n ≤ L) :
    m * G.card ≤ 560 * (1+c) * Fintype.card V := by
  let T := L + 2*2^n
  have lo := sum_le_sum (s := G) fun i hi =>
    earned n k m c (P.p i) T (P.A i) (P.H i) (P.few i hi) (P.holes i hi) hm hk hkn
      (by unfold T; have := P.range i hi; omega)
  rw [sum_const, nsmul_eq_mul, Nat.cast_id, ← Finset.mul_sum, sum_comm] at lo
  have hi := sum_le_sum (s := Finset.range (T+1)) fun t _ => P.row hc t
  rw [sum_add_distrib, ← Finset.sum_mul] at hi
  have cap : ∑ t ∈ Finset.range (T+1), (P.U t).card ≤ (22+c) * Fintype.card V :=
    budget n k c T _ _ _ _ (by unfold T; omega)
  have fees := direct n k T G P.rank P.D hkn P.capacity
  have both := lo.trans (Nat.mul_le_mul_left 4
    (hi.trans (Nat.add_le_add (Nat.mul_le_mul_right _ cap) fees)))
  apply Nat.le_of_mul_le_mul_right _ (Nat.two_pow_pos n)
  linarith only [both, Nat.zero_le (c * Fintype.card V * 2^n), Nat.zero_le (Fintype.card V * 2^n)]

#print axioms row
#print axioms volume
end SparseTrace
end PartialRead
