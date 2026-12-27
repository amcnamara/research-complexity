import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.SDiff
import Mathlib.Data.Nat.Basic

/-! Finite selection and the final decision contradiction for two fixed passes. -/

namespace StageReview
open Finset

section Selection
variable {I J : Type} [DecidableEq I]

/-- One choice can leave at most a reciprocal fraction of the stages
uncovered, even when the exceptional choices depend on the stage. -/
theorem reduce (P : Finset I) (T : Finset J) (bad : J → Finset I)
    (b d : ℕ) (few : ∀ t ∈ T, (bad t).card ≤ b)
    (room : d * b < P.card) :
    ∃ i ∈ P, (T.filter fun t => i ∈ bad t).card * d ≤ T.card := by
  have count :
      ∑ i ∈ P, (T.filter fun t => i ∈ bad t).card ≤ T.card * b := by
    calc
      _ = ∑ i ∈ P, ∑ t ∈ T, if i ∈ bad t then 1 else (0 : ℕ) := by
        simp only [sum_boole, Nat.cast_id]
      _ = ∑ t ∈ T, (P.filter fun i => i ∈ bad t).card := by
        rw [sum_comm]
        simp only [sum_boole, Nat.cast_id]
      _ ≤ ∑ _t ∈ T, b := sum_le_sum fun t ht =>
        le_trans (card_le_card (fun _ hi => (mem_filter.mp hi).2)) (few t ht)
      _ = _ := by simp
  classical
  by_contra! no
  have nonempty : P.Nonempty := card_pos.mp (Nat.zero_lt_of_lt room)
  have lt : P.card * T.card < (∑ i ∈ P, (T.filter fun t => i ∈ bad t).card) * d := by
    rw [sum_mul]
    simpa using (sum_lt_sum_of_nonempty nonempty no)
  apply (not_le.mpr lt)
  calc
    _ ≤ T.card * b * d := Nat.mul_le_mul_right d count
    _ = d * b * T.card := by ac_rfl
    _ ≤ P.card * T.card := Nat.mul_le_mul_right T.card room.le

/-- A bounded number of mutually compatible choices covers every stage.
The symmetric conflicts include any interaction of supports with target
parts. The actual threshold stage can be selected after this set. -/
theorem cover (bad : J → Finset I) (clash : I → Finset I) (b d h r : ℕ)
    (both : ∀ i k, k ∈ clash i → i ∈ clash k)
    (P : Finset I) (T : Finset J)
    (few : ∀ t ∈ T, (bad t).card ≤ b)
    (degree : ∀ i ∈ P, (clash i).card ≤ h)
    (room : d * b + r * h < P.card)
    (small : T.card < d ^ r) :
    ∃ W : Finset I, W ⊆ P ∧ W.card ≤ r ∧
      (∀ i ∈ W, ∀ k ∈ W, i ≠ k → k ∉ clash i) ∧
      ∀ t ∈ T, ∃ i ∈ W, i ∉ bad t := by
  induction r generalizing P T with
  | zero =>
    rw [pow_zero] at small
    have empty : T = ∅ := card_eq_zero.mp (by omega)
    exact ⟨∅, by simp [empty]⟩
  | succ r ih =>
    rw [Nat.succ_mul] at room
    obtain ⟨i, hi, reduceSize⟩ := reduce P T bad b d few (by omega)
    let Q := P \ clash i
    let R := T.filter fun t => i ∈ bad t
    have sub : Q ⊆ P := sdiff_subset
    have room' : d * b + r * h < Q.card := by
      have bound : P.card ≤ Q.card + (clash i).card := by
        have incl : P ⊆ Q ∪ clash i := by
          intro k hk
          by_cases hc : k ∈ clash i
          · exact mem_union_right _ hc
          · exact mem_union_left _ (mem_sdiff.mpr ⟨hk,hc⟩)
        exact le_trans (card_le_card incl) (card_union_le _ _)
      have := degree i hi
      omega
    have small' : R.card < d ^ r := by
      rw [pow_succ] at small
      by_contra! ge
      exact (not_le.mpr small) (le_trans (Nat.mul_le_mul_right d ge) reduceSize)
    obtain ⟨W, inside, bound, compat, covers⟩ :=
      ih Q R (fun t ht => few t (mem_filter.mp ht).1)
        (fun k hk => degree k (sub hk)) room' small'
    refine ⟨insert i W, insert_subset hi (Subset.trans inside sub),
      le_trans (card_insert_le i W) (Nat.succ_le_succ bound), ?_, ?_⟩
    · intro a ha k hk diff
      rcases mem_insert.mp ha with rfl | haW
      · rcases mem_insert.mp hk with rfl | hk
        · exact (diff rfl).elim
        · exact (mem_sdiff.mp (inside hk)).2
      · rcases mem_insert.mp hk with rfl | hk
        · exact fun e => (mem_sdiff.mp (inside haW)).2 (both _ _ e)
        · exact compat a haW k hk diff
    · intro t ht
      by_cases fail : i ∈ bad t
      · obtain ⟨k, hk, ok⟩ := covers t (mem_filter.mpr ⟨ht,fail⟩)
        exact ⟨k, mem_insert_of_mem hk, ok⟩
      · exact ⟨i, mem_insert_self _ _, fail⟩

end Selection

section Readout
variable {I R A : Type}

/-- Any deterministic decoder fails on the proposed change.
The record includes the entire parity vector and the outside word.
Each reader is local only after this record is fixed. -/
theorem twoTargets (Y : (I → Bool) → Prop)
    (record : (I → Bool) → A)
    (pins : R → Finset I)
    (reply : A → R → (I → Bool) → Bool)
    (locality : ∀ a r x z, (∀ i ∈ pins r, x i = z i) → reply a r x = reply a r z)
    (dec : A → (R → Bool) → Bool)
    (exactness : ∀ x, dec (record x) (fun r => reply (record x) r x) = true ↔ Y x)
    (x z : I → Bool) (pos : Y x) (neg : ¬ Y z) (same : record x = record z)
    (targets : Finset R) (ref : R → Bool)
    (away : ∀ r ∉ targets, ∀ i ∈ pins r, x i = z i)
    (before : ∀ r ∈ targets, reply (record x) r x ≠ ref r)
    (after : ∀ r ∈ targets, reply (record x) r z ≠ ref r) : False := by
  classical
  have equal : (fun r => reply (record x) r x) = (fun r => reply (record x) r z) := by
    funext r
    by_cases mem : r ∈ targets
    · have hl := before r mem
      have hr := after r mem
      cases l : reply (record x) r x <;> cases h : reply (record x) r z <;>
        cases e : ref r <;> simp_all only [Bool.false_eq_true, Bool.true_eq_false,
          ne_eq, not_true_eq_false, not_false_eq_true]
    · exact locality _ _ _ _ (away r mem)
  apply neg
  apply (exactness z).mp
  rw [← same, ← equal]
  exact (exactness x).mpr pos

end Readout

#print axioms reduce
#print axioms cover
#print axioms twoTargets

end StageReview
