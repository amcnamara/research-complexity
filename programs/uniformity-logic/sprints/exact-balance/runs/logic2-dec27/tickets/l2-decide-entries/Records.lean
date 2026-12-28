import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Union
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace CountedRecords
open Finset

-- Independent existential bit tests at a nonempty slot with no pair
-- are the bits of any fixed returning value.
theorem bitAt (V : ℕ → Prop) (i : ℕ) (hi : V i)
    (noPair : ¬ ∃ a b, V a ∧ V b ∧ a ≠ b) (test : ℕ → Prop) :
    (∃ a, V a ∧ test a) ↔ test i := by
  constructor
  · rintro ⟨a,h,t⟩
    have eq : a = i := by
      by_contra ne
      exact noPair ⟨a,i,h,hi,ne⟩
    exact eq ▸ t
  · exact fun t => ⟨i,hi,t⟩

theorem phantom : (1 : ℕ) ||| 2 = 3 ∧ 3 ∉ ({1,2} : Finset ℕ) := by decide

-- Check adjacent endpoints with the predecessor state supplied in the word.
-- "next" includes the last short piece and any clock/space failure behavior.
theorem chain {σ : Type} (next : ℕ → σ → σ) (real recd : ℕ → σ) (m : ℕ)
    (init : recd 0 = real 0) (actual : ∀ i < m, real (i+1) = next i (real i)) :
    (∃ i < m, recd (i+1) ≠ next i (recd i)) ↔
      (∃ j ≤ m, recd j ≠ real j) := by
  constructor
  · rintro ⟨i,h,bad⟩
    by_contra! exactAt
    exact bad (by rw [exactAt (i+1) h, exactAt i h.le, actual i h])
  · rintro ⟨j,h,bad⟩
    by_contra! ok
    apply bad
    clear bad
    induction j with
    | zero => exact init
    | succ j ih =>
      have hj : j < m := h
      rw [ok j hj, ih hj.le, actual j hj]

-- One correct record per seed, all tags accepted for every incorrect record.
theorem balance (seeds : Finset ℕ) (F R : ℤ) (z : ℕ → ℤ) :
    F + seeds.card - 2 * seeds.card * R +
    (∑ u ∈ seeds, (2 * (R-1) + 1 + z u)) = F + ∑ u ∈ seeds, z u := by
  rw [sum_add_distrib, sum_const, nsmul_eq_mul]
  ring

theorem endpoint (words F score : ℤ)
    (lo : 3*F < 2*words) (hi : 2*words < 3*(F+1)) :
    2*words ≤ 3*(F+score) ↔ 0 < score := by omega

-- A default with the wrong bit can be replaced by a valid choice with
-- any of K extra bit patterns. Sum these bounds over the questions.
theorem fewWrong (Q A : Finset ℕ) (bad : ℕ → Finset ℕ) (K : ℕ)
    (pop : 0 < A.card) (room : 2*Q.card < K)
    (copies : ∀ i ∈ Q, (bad i).card * K ≤ A.card) :
    2 * (Q.biUnion bad).card < A.card := by
  have b : (Q.biUnion bad).card * K ≤ Q.card * A.card := by
    calc
      _ ≤ (∑ i ∈ Q, (bad i).card) * K :=
        Nat.mul_le_mul_right _ card_biUnion_le
      _ = ∑ i ∈ Q, (bad i).card * K := sum_mul _ _ _
      _ ≤ ∑ _ ∈ Q, A.card := sum_le_sum copies
      _ = _ := by simp
  apply (Nat.mul_lt_mul_right (by omega : 0 < K)).mp
  calc
    _ = 2 * ((Q.biUnion bad).card * K) := Nat.mul_assoc _ _ _
    _ ≤ 2 * (Q.card * A.card) := Nat.mul_le_mul_left _ b
    _ = (2*Q.card)*A.card := (Nat.mul_assoc _ _ _).symm
    _ < K*A.card := (Nat.mul_lt_mul_right pop).mpr room
    _ = _ := Nat.mul_comm _ _

-- Before using the promise there can be at most one strict winner.
theorem uniqueHigh (A high : Finset ℕ) (propose : ℕ → ℕ)
    (wins : ∀ i ∈ high, A.card < 2 * (A.filter fun u => propose u = i).card) :
    high.card ≤ 1 := by
  apply card_le_one.mpr
  intro i hi j hj
  by_contra ne
  let B := A.filter fun u => propose u = i
  let C := A.filter fun u => propose u = j
  have apart : Disjoint B C := by
    apply disjoint_left.mpr
    intro x hx hy
    exact ne ((mem_filter.mp hx).2.symm.trans (mem_filter.mp hy).2)
  have both : B.card + C.card ≤ A.card := by
    rw [← card_union_of_disjoint apart]
    exact card_le_card (union_subset (filter_subset _ A) (filter_subset _ A))
  have h₁ : A.card < 2 * B.card := wins i hi
  have h₂ : A.card < 2 * C.card := wins j hj
  omega

theorem failsCover (A bad cover : Finset ℕ) (propose : ℕ → ℕ) (i : ℕ)
    (few : 2 * bad.card < A.card)
    (good : ∀ u ∈ A, u ∉ bad → propose u = i) (absent : i ∉ cover) :
    A.card < 2 * (A.filter fun u => propose u = i).card ∧ i ∉ cover := by
  have sub : A ⊆ bad ∪ A.filter fun u => propose u = i := by
    intro u hu
    by_cases h : u ∈ bad
    · exact mem_union.mpr (.inl h)
    · exact mem_union.mpr (.inr (mem_filter.mpr ⟨hu,good u hu h⟩))
  have b := (card_le_card sub).trans (card_union_le _ _)
  exact ⟨by omega, absent⟩

#print axioms bitAt
#print axioms phantom
#print axioms chain
#print axioms balance
#print axioms endpoint
#print axioms fewWrong
#print axioms uniqueHigh
#print axioms failsCover
end CountedRecords
