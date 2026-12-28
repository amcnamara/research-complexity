import Records
import Volume

/-! Compress an actual execution to its sequence of table tests.
The full past is repeated at and beyond table exhaustion. -/
namespace Revisit
open Finset
open scoped Classical
noncomputable section

def spanSize (n : ℕ) := 2^((n+1)/2)

structure Paths {I V : Type} [Fintype I] [DecidableEq I]
    (R : Records I V) (x : Table I) (n : ℕ) where
  row : I → ℕ → V
  pivot : I → ℕ
  bounds : I → Finset ℕ
  run : V → ℕ
  rank : ∀ i s, (R.past (row i s)).card = min s (2^n)
  grow : ∀ i s t, s ≤ t → R.past (row i s) ⊆ R.past (row i t)
  seen : ∀ i s, i ∈ R.past (row i s) ↔ pivot i < s
  target : ∀ i, pivot i < 2^n
  count : ∀ i, (bounds i).card ≤ 2*n+1
  stops : ∀ i a, a ∈ bounds i → a ≤ 2^n
  visits : ∀ i s, s < 2^n → R.visit (row i s) x i
  pos : ∀ i s, s < 2^n → 0 < run (row i s)
  end_past : ∀ i s, s < 2^n →
    R.past (R.leave (row i s) x) = R.past (row i (s+run (row i s)))
  address : ∀ i s, s+run (row i s) < 2^n → s+run (row i s) ∈ bounds i
  first : ∀ i a, a ∈ bounds i → ∀ s < a,
    s+run (row i s) ∈ bounds i ∧ s+run (row i s) ≤ a

namespace Paths
variable {I V : Type} [Fintype I] [DecidableEq I]
  {R : Records I V} {x : Table I} {n : ℕ} (P : Paths R x n)

def Early (i : I) : Prop :=
  P.pivot i < spanSize n ∨ ∃ a ∈ P.bounds i, a ≤ P.pivot i ∧ P.pivot i < a + spanSize n

def early := univ.filter P.Early
def late := univ.filter fun i => ¬P.Early i

theorem split : P.early.card + P.late.card = Fintype.card I := by
  rw [early,late,card_filter,card_filter,← sum_add_distrib,← card_univ,card_eq_sum_ones]
  exact sum_congr rfl fun i _ => by by_cases h : P.Early i <;> simp [h]

def window (i : I) := Ico (P.pivot i - spanSize n) (P.pivot i)

lemma serve {i : I} (hi : i ∈ P.late) {s : ℕ} (hs : s ∈ P.window i) :
    i ∈ R.served (P.row i s) x := by
  obtain ⟨lo,lt⟩ := mem_Ico.mp hs
  have real := lt.trans (P.target i)
  have pos := P.pos i s real
  have last : P.pivot i < s + P.run (P.row i s) := by
    by_contra! stop
    have mark := P.address i s (stop.trans_lt (P.target i))
    exact (mem_filter.mp hi).2 (Or.inr ⟨_,mark,stop,by omega⟩)
  refine mem_filter.mpr ⟨mem_sdiff.mpr ⟨?_,?_⟩,P.visits i s real⟩
  · rw [P.end_past i s real]
    exact (P.seen i _).mpr last
  exact fun h => (Nat.not_lt_of_ge lt.le) ((P.seen i s).mp h)

variable [Fintype V]

theorem deep (bound : ∀ u, (R.served u x).card < 4*n) :
    P.late.card * spanSize n ≤ Fintype.card V * (4*n) := by
  let covered := fun i => univ.filter (fun u : V => i ∈ R.served u x)
  have steps (i) (hi : i ∈ P.late) : spanSize n ≤ (covered i).card := by
    have enough : spanSize n ≤ P.pivot i :=
      le_of_not_gt fun low => (mem_filter.mp hi).2 (Or.inl low)
    have eq : (P.window i).card = spanSize n := by rw [window,Nat.card_Ico]; omega
    rw [← eq]
    apply card_le_card_of_injOn (P.row i)
    · exact fun s hs => mem_filter.mpr ⟨mem_univ _,P.serve hi hs⟩
    intro s hs t ht e
    have h := congrArg (fun u => (R.past u).card) e
    have a := (mem_Ico.mp (show s ∈ P.window i from hs)).2.trans (P.target i)
    have b := (mem_Ico.mp (show t ∈ P.window i from ht)).2.trans (P.target i)
    simpa only [P.rank,min_eq_left a.le,min_eq_left b.le] using h
  have low := sum_le_sum steps
  simp only [sum_const,nsmul_eq_mul,Nat.cast_id,covered,card_filter] at low
  rw [sum_comm] at low
  have atGate (u : V) (_ : u ∈ univ) :
      (∑ i ∈ P.late, if i ∈ R.served u x then 1 else 0) ≤ 4*n := by
    rw [← card_filter]
    exact (card_le_card (show P.late.filter (fun i => i ∈ R.served u x) ⊆ R.served u x
      from fun _ h => (mem_filter.mp h).2)).trans (bound u).le
  have high := sum_le_sum atGate
  rw [sum_const,nsmul_eq_mul,Nat.cast_id,card_univ] at high
  exact low.trans high

#print axioms deep
end Paths
end
end Revisit
