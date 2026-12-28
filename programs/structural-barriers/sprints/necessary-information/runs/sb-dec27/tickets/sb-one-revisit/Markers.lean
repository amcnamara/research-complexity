import Paths
import Mathlib.Data.Fintype.Sum

/-! Use table ranks, so coincident address tests need only one marker.
The extra ranks in the endpoint type never execute any queries. -/
namespace Revisit.Paths
open Finset
open scoped Classical
noncomputable section
variable {I V : Type} [Fintype I] [DecidableEq I]
  {R : Records I V} {x : Table I} {n : ℕ} (P : Paths R x n)

abbrev Label (V : Type) (n : ℕ) := V ⊕ Fin (2^(n+1)+1)

def slot (i : I) (s : ℕ) : Label V n :=
  if s = 0 then .inr 0
  else if s < 2^n then .inl (P.row i s)
  else .inr ⟨min s (2^(n+1)),Nat.lt_succ_of_le (min_le_right _ _)⟩

def positions (R : Records I V) (e : Label V n) : Finset I :=
  Sum.elim R.past (fun t => if t.val = 0 then ∅ else univ) e

def time (R : Records I V) (e : Label V n) :=
  Sum.elim (fun v => (R.past v).card) Fin.val e

def lag (e : Label V n) := Sum.elim (fun v => P.run v - 1) (fun _ => 0) e

def marks (i : I) := insert 0 ((P.bounds i).image fun j => j - 1)

lemma room (i : I) : (P.marks i).card ≤ 2*(n+1) := by
  unfold marks
  apply (card_insert_le _ _).trans
  have bound := card_image_le (s := P.bounds i) (f := fun j => j - 1)
  have := P.count i
  omega

lemma recent (i : I) (hi : i ∈ P.early) (lo : spanSize n ≤ P.pivot i) :
    ∃ a ∈ P.marks i, a < P.pivot i ∧ P.pivot i ≤ a + spanSize n := by
  obtain ⟨a,ha,le,close⟩ := (mem_filter.mp hi).2.resolve_left (not_lt_of_ge lo)
  exact ⟨a-1,mem_insert_of_mem (mem_image.mpr ⟨a,ha,rfl⟩),by omega,by omega⟩

lemma mark_after (i : I) (a : ℕ) (ha : a ∈ P.marks i) (s : ℕ) (sa : s ≤ a) :
    s + P.lag (P.slot i s) ∈ P.marks i ∧ s + P.lag (P.slot i s) ≤ a := by
  by_cases z : s = 0
  · subst s
    simp [slot,lag,marks]
  obtain eq|mem := mem_insert.mp ha
  · omega
  obtain ⟨j,hj,rfl⟩ := mem_image.mp mem
  have lt : s < j := by omega
  have hs := lt.trans_le (P.stops i j hj)
  obtain ⟨hit,le⟩ := P.first i j hj s lt
  have pos := P.pos i s hs
  simp only [slot,if_neg z,if_pos hs,lag,Sum.elim_inl]
  exact ⟨mem_insert_of_mem (mem_image.mpr ⟨_,hit,by omega⟩),by omega⟩

lemma past (num : Fintype.card I = 2^n) (i : I) (s : ℕ) :
    positions R (P.slot i s) = R.past (P.row i s) := by
  by_cases z : s = 0
  · subst s
    simpa [positions,slot] using (card_eq_zero.mp
      (show (R.past (P.row i 0)).card = 0 by rw [P.rank,zero_min])).symm
  by_cases lt : s < 2^n
  · simp [slot,z,lt,positions]
  have full := eq_univ_of_card (R.past (P.row i s))
    (by rw [num,P.rank,min_eq_right (by omega)])
  have pos : min s (2^(n+1)) ≠ 0 := by have := Nat.two_pow_pos (n+1); omega
  simp [positions,slot,z,lt,pos,full]

def trace (num : Fintype.card I = 2^n) :
    Slack.Traces (n+1) (2^(n+1)) P.early (Label V n) where
  root := .inr 0
  stop := .inr ⟨2^(n+1),Nat.lt_succ_self _⟩
  rank := time R
  lag := P.lag
  read := positions R
  atRank := P.slot
  pivot := P.pivot
  addr := P.marks
  start i _ := by simp [slot]
  rank_ok i _ s hs := by
    by_cases z : s = 0
    · simp [time,slot,z]
    by_cases lt : s < 2^n
    · simp [time,slot,z,lt,P.rank,min_eq_left lt.le]
    simp [time,slot,z,lt,min_eq_left hs]
  beyond i _ s hs := by
    have big : 2^n < s := (Nat.pow_le_pow_right (by decide : 0 < 2) (Nat.le_succ n)).trans_lt hs
    simp [slot,show s ≠ 0 by omega,show ¬s < 2^n by omega,min_eq_right hs.le]
  progress i _ s t st := by
    rw [P.past num,P.past num]
    have sub := P.grow i s t st
    refine ⟨sub,?_⟩
    rw [card_sdiff sub,P.rank,P.rank]
    omega
  seen i _ t := by rw [P.past num,P.seen]
  in_range i _ := (P.target i).trans_le (Nat.pow_le_pow_right (by decide) (Nat.le_succ n))
  few_addresses i _ := P.room i
  recent i hi := P.recent i hi
  next i _ := P.mark_after i

variable [Fintype V]
theorem shallow (num : Fintype.card I = 2^n) (hn : 8 ≤ n) (N : ℕ)
    (path : 2^n+1 ≤ N) (records : Fintype.card V ≤ 2*N) :
    n * P.early.card ≤ 1344*N := by
  have eq : Fintype.card (Label V n) = Fintype.card V + (2^(n+1)+1) := by
    unfold Label
    rw [Fintype.card_sum,Fintype.card_fin]
  have low : 2^(n+1)+1 ≤ Fintype.card (Label V n) := by omega
  have bound := (P.trace num).volume (by omega) low le_rfl
  refine (Nat.mul_le_mul_right P.early.card (Nat.le_succ n)).trans (bound.trans ?_)
  rw [eq,pow_succ]
  omega

#print axioms trace
#print axioms shallow
end
end Revisit.Paths
