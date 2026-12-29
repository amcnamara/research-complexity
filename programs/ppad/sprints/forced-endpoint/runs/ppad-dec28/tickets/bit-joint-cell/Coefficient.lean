import Mathlib.Combinatorics.Hall.Finite
import Mathlib.Data.Fintype.Perm
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Ring.Finset

/-! The matching and noncancellation steps of avoidance.md, after choosing a cut.
A slot is a pair of a row and one proposed value. Columns are retained coordinates. -/
namespace JointCell
open Finset Equiv
variable {I C A : Type*} [DecidableEq C]

/-- Count retained incidences from the two ends. -/
theorem twice (N : I → Finset C) (rows : Finset I) (cols : Finset C)
    (inCols : ∀ i ∈ rows, N i ⊆ cols)
    (atMost : ∀ c, (rows.filter (fun i => c ∈ N i)).card ≤ 2) :
    (∑ i ∈ rows, (N i).card) ≤ 2 * cols.card := by
  calc
    _ = ∑ i ∈ rows, (cols.filter (fun c => c ∈ N i)).card := by
      refine sum_congr rfl fun i hi => ?_
      have eq : cols.filter (fun c => c ∈ N i) = N i := by
        ext c
        exact mem_filter.trans (and_iff_right_of_imp (fun h => inCols i hi h))
      rw [eq]
    _ = ∑ c ∈ cols, (rows.filter (fun i => c ∈ N i)).card := by
      simp only [card_filter]
      exact sum_comm
    _ ≤ ∑ _c ∈ cols, 2 := sum_le_sum (fun c _ => atMost c)
    _ = _ := by simp [Nat.mul_comm]

variable [Fintype A] [Fintype I] [DecidableEq I]

/-- Two coordinates per slot in a row suffice when columns occur in at most two rows. -/
theorem assign (row : A → I) (N : I → Finset C)
    (enough : ∀ i, 2 * (univ.filter (fun a => row a = i)).card ≤ (N i).card)
    (sparse : ∀ c, (univ.filter (fun i => c ∈ N i)).card ≤ 2) :
    ∃ f : A → C, Function.Injective f ∧ ∀ a, f a ∈ N (row a) := by
  apply (all_card_le_biUnion_card_iff_existsInjective' (fun a => N (row a))).mp
  intro s
  have count :
      (∑ i ∈ s.image row, (s.filter (fun a => row a = i)).card) = s.card := by
    rw [sum_card_fiberwise_eq_card_filter, filter_true_of_mem]
    exact fun a ha => mem_image_of_mem row ha
  apply Nat.le_of_mul_le_mul_left _ (by decide : 0 < 2)
  calc
    2 * s.card = ∑ i ∈ s.image row, 2 * (s.filter (fun a => row a = i)).card := by
      rw [← mul_sum, count]
    _ ≤ ∑ i ∈ s.image row, (N i).card := by
      refine sum_le_sum fun i _ => le_trans (Nat.mul_le_mul_left 2 ?_) (enough i)
      exact card_le_card (filter_subset_filter _ (subset_univ s))
    _ ≤ _ := by
      apply twice
      · intro i hi c hc
        obtain ⟨a, ha, rfl⟩ := mem_image.mp hi
        exact mem_biUnion.mpr ⟨a, ha, hc⟩
      · intro c
        exact le_trans (card_le_card (filter_subset_filter _ (subset_univ _))) (sparse c)

variable [DecidableEq A]

/-- The matching term fixes the sign of every nonzero permutation term. -/
theorem noCancellation (w : A → A → ℝ)
    (diagonal : ∀ a, w a a ≠ 0)
    (same : ∀ a b, 0 ≤ w a b * w b b) :
    (∑ p : Perm A, ∏ a, w a (p a)) ≠ 0 := by
  have pos : 0 < (∑ p : Perm A, ∏ a, w a (p a)) * ∏ a, w a a := by
    rw [sum_mul]
    apply sum_pos'
    · intro p _
      rw [← Equiv.prod_comp p (fun a => w a a), ← prod_mul_distrib]
      exact prod_nonneg (fun a _ => same a (p a))
    · refine ⟨Equiv.refl A, mem_univ _, ?_⟩
      exact mul_self_pos.mpr (prod_ne_zero_iff.mpr fun a _ => diagonal a)
  intro h
  rw [h, zero_mul] at pos
  exact lt_irrefl _ pos

/-- Index the chosen columns by matched slots. The displayed sum is (3),
with row signs and the singleton factor already included in w. -/
theorem coefficient (row : A → I) (N : I → Finset C) (w : I → C → ℝ)
    (enough : ∀ i, 2 * (univ.filter (fun a => row a = i)).card ≤ (N i).card)
    (sparse : ∀ c, (univ.filter (fun i => c ∈ N i)).card ≤ 2)
    (present : ∀ i c, c ∈ N i → w i c ≠ 0)
    (aligned : ∀ i j c, c ∈ N j → 0 ≤ w i c * w j c) :
    ∃ f : A → C, Function.Injective f ∧ (∀ a, f a ∈ N (row a)) ∧
      (∑ p : Perm A, ∏ a, w (row a) (f (p a))) ≠ 0 := by
  obtain ⟨f, hf, hit⟩ := assign row N enough sparse
  refine ⟨f, hf, hit, noCancellation (fun a b => w (row a) (f b)) ?_ ?_⟩
  · exact fun a => present _ _ (hit a)
  · exact fun a b => aligned _ _ _ (hit b)

#print axioms twice
#print axioms assign
#print axioms noCancellation
#print axioms coefficient
end JointCell
