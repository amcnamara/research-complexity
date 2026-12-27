import Endpoints

/-! A single fixed table and seed. One rank per read, irrespective
of physical layout. After exhaustion all rows can use any one terminal
because its set of table coordinates is the full set. -/

namespace Slack
open Finset

variable {I V : Type} [DecidableEq I] [DecidableEq V] [Fintype V]
variable {n L : ℕ} {G : Finset I}

structure Traces (n L : ℕ) (G : Finset I) (V : Type) where
  root : V
  stop : V
  rank : V → ℕ
  lag : V → ℕ
  read : V → Finset I
  atRank : I → ℕ → V
  pivot : I → ℕ
  addr : I → Finset ℕ
  start : ∀ i ∈ G, atRank i 0 = root
  rank_ok : ∀ i ∈ G, ∀ t ≤ L, rank (atRank i t) = t
  beyond : ∀ i ∈ G, ∀ t, L < t → atRank i t = stop
  progress : ∀ i ∈ G, ∀ s t, s ≤ t →
    read (atRank i s) ⊆ read (atRank i t) ∧
    (read (atRank i t) \ read (atRank i s)).card ≤ t-s
  seen : ∀ i ∈ G, ∀ t, i ∈ read (atRank i t) ↔ pivot i < t
  in_range : ∀ i ∈ G, pivot i < L
  few_addresses : ∀ i ∈ G, (addr i).card ≤ 2*n
  recent : ∀ i ∈ G, 2^(n/2) ≤ pivot i →
    ∃ a ∈ addr i, a < pivot i ∧ pivot i ≤ a + 2^(n/2)
  next : ∀ i ∈ G, ∀ a ∈ addr i, ∀ s ≤ a,
    s + lag (atRank i s) ∈ addr i ∧ s + lag (atRank i s) ≤ a

namespace Traces
variable (P : Traces n L G V)
def U (t : ℕ) := endpoints n P.rank P.lag P.root P.stop t

theorem right (t : ℕ) (i : I) (hi : i ∈ G) : P.atRank i t ∈ P.U t := by
  by_cases h : t ≤ L
  · exact mem_insert_of_mem (mem_insert_of_mem (mem_filter.mpr
      ⟨mem_univ _, mem_insert.mpr (Or.inl (P.rank_ok i hi t h).symm)⟩))
  rw [P.beyond i hi t (by omega)]
  exact mem_insert_of_mem (mem_insert_self _ _)

theorem left (hn : 8 ≤ n) (i : I) (hi : i ∈ G) (e t : ℕ) (he : e ∈ levels n)
    (ht : t ∈ keep (P.pivot i) (P.addr i) e) :
    ∃ s ≤ P.pivot i, t ≤ s + 6*2^e ∧ P.atRank i s ∈ P.U t := by
  have band₁ := mem_Ioc.mp (mem_sdiff.mp ht).1
  by_cases h : P.pivot i < 4*2^e
  · refine ⟨0, Nat.zero_le _, by omega, ?_⟩
    rw [P.start i hi]
    exact mem_insert_self _ _
  let s := t - 5*2^e
  have hs : t = s + 5*2^e := by unfold s; omega
  have hd := Nat.pow_le_pow_right (by decide : 0 < 2) (mem_Ico.mp he).1
  have dm : 16 ≤ 2^e := Nat.pow_le_pow_right (by decide : 0 < 2)
    (show 4 ≤ e from by have := (mem_Ico.mp he).1; omega)
  obtain ⟨a, ha, hap, hpa⟩ := P.recent i hi (by omega)
  obtain ⟨hit, close⟩ := P.next i hi a ha s (by omega)
  have avoid : t ∉ spoil (s + P.lag (P.atRank i s)) e := fun h' =>
    (mem_sdiff.mp ht).2 (mem_biUnion.mpr ⟨_, hit, h'⟩)
  rw [spoil, mem_Ioc] at avoid
  have dvd : 16 ∣ 2^e := pow_dvd_pow 2 (show 4 ≤ e by have := (mem_Ico.mp he).1; omega)
  have rem := Nat.mod_eq_zero_of_dvd dvd
  have vr : e ∈ viable n (P.lag (P.atRank i s)) := mem_filter.mpr ⟨he, by omega⟩
  have hr := P.rank_ok i hi s (by have := P.in_range i hi; omega)
  refine ⟨s, by omega, by omega, mem_insert_of_mem (mem_insert_of_mem
    (mem_filter.mpr ⟨mem_univ _, mem_insert.mpr (Or.inr ?_)⟩))⟩
  exact mem_image.mpr ⟨e, vr, by rw [hr, ← hs]⟩

theorem row (hn : 8 ≤ n) (t : ℕ) :
    ∑ i ∈ G, tick n (P.pivot i) (P.addr i) t ≤ (P.U t).card * (6*2^n) := by
  let w := fun i => tick n (P.pivot i) (P.addr i) t
  let J := G.filter (fun i => 0 < w i)
  have heq : ∑ i ∈ G, w i = ∑ i ∈ J, w i := by
    unfold J
    rw [sum_filter]
    refine sum_congr rfl fun i _ => ?_
    split <;> omega
  refine heq.trans_le (contract J (P.U t) P.read w (6*2^n) ?_)
  intro i hi
  obtain ⟨hG, hpos⟩ := mem_filter.mp hi
  have hx : ∃ e ∈ levels n, t ∈ keep (P.pivot i) (P.addr i) e := by
    by_contra! bad
    have hzero : w i = 0 := sum_eq_zero fun e he => if_neg (bad e he)
    omega
  obtain ⟨e, he, ht⟩ := hx
  obtain ⟨s, hs, hst, huv⟩ := P.left hn i hG e t he ht
  have hpt := mem_Ioc.mp (mem_sdiff.mp ht).1
  obtain ⟨inc, bound⟩ := P.progress i hG s t (by omega)
  refine ⟨_, huv, _, P.right t i hG, (P.seen i hG s).not.mpr (by omega),
    (P.seen i hG t).mpr (by omega), P.read (P.atRank i t) \ P.read (P.atRank i s), ?_, ?_⟩
  · have hw : w i = 2^(n-e) := tick_eq he ht
    rw [hw]
    refine (Nat.mul_le_mul_right _ (bound.trans (show t-s ≤ 6*2^e by omega))).trans ?_
    rw [Nat.mul_assoc, Nat.mul_comm (2^e), Nat.pow_sub_mul_pow 2 (mem_Ico.mp he).2.le]
  intro j _ hj
  exact ⟨fun h => inc h, fun h => by
    by_contra h'
    exact hj (mem_sdiff.mpr ⟨h, h'⟩)⟩

include P in
theorem volume (hn : 8 ≤ n) (hlen : L+1 ≤ Fintype.card V) (fill : 2^n ≤ L) :
    n * G.card ≤ 336 * Fintype.card V := by
  let T := L + 2*2^n
  have lo := sum_le_sum (s := G) fun i hi =>
    earned n (P.pivot i) T (P.addr i) (P.few_addresses i hi)
      (by unfold T; have := P.in_range i hi; omega)
  rw [sum_const, nsmul_eq_mul, Nat.cast_id, ← Finset.mul_sum, sum_comm] at lo
  have top := sum_le_sum (s := range (T+1)) fun t _ => P.row hn t
  rw [← Finset.sum_mul] at top
  have cap : ∑ t ∈ range (T+1), (P.U t).card ≤ 14 * Fintype.card V :=
    budget n T _ _ _ _ (by unfold T; omega)
  have both := lo.trans (Nat.mul_le_mul_left 4
    (top.trans (Nat.mul_le_mul_right _ cap)))
  apply Nat.le_of_mul_le_mul_right _ (Nat.two_pow_pos n)
  convert both using 1 <;> ring

#print axioms row
#print axioms volume
end Traces
end Slack
