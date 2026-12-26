import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic

namespace OrderingPeak
open Finset
open scoped Classical

/-- The charged neighbors of saturated vertices are distinct.
Only the saturated vertices missing from the old cover cost new rows. -/
theorem extendCover {V : Type*} [DecidableEq V] (positive unread : V → V → Prop)
    (sat old : Finset V) (extra : V → Finset V) (k R : ℕ) (hR : 0 < R)
    (covered : ∀ x y, positive x y → x ∈ old ∨ y ∈ old)
    (unseen : ∀ x y, unread x y → x ∈ sat ∨ y ∈ sat)
    (size : old.card ≤ k)
    (privateLists : Set.PairwiseDisjoint (↑sat : Set V) extra)
    (edges : ∀ x ∈ sat, ∀ y ∈ extra x, positive x y)
    (quota : ∀ x ∈ sat, (extra x).card = R) :
    let rows := old ∪ sat
    rows.card ≤ k + k / R ∧
      (∀ x y, positive x y ∨ unread x y → x ∈ rows ∨ y ∈ rows) := by
  intro rows
  constructor
  · have disj : Set.PairwiseDisjoint (↑(sat \ old) : Set V) extra :=
      fun _x hx _y hy hne => privateLists (mem_sdiff.mp hx).1 (mem_sdiff.mp hy).1 hne
    have sub : (sat \ old).biUnion extra ⊆ old := by
      intro y hy
      obtain ⟨x, hx, hyx⟩ := mem_biUnion.mp hy
      obtain ⟨hs, ho⟩ := mem_sdiff.mp hx
      exact (covered x y (edges x hs y hyx)).resolve_left ho
    have cost := (card_le_card sub).trans size
    rw [card_biUnion disj] at cost
    have price : (sat \ old).card ≤ k / R := by
      apply (Nat.le_div_iff_mul_le hR).mpr
      calc
        _ = ∑ _x ∈ sat \ old, R := by simp
        _ = ∑ x ∈ sat \ old, (extra x).card :=
          sum_congr rfl fun x h => (quota x (mem_sdiff.mp h).1).symm
        _ ≤ k := cost
    have eq : rows = old ∪ (sat \ old) := by
      ext x
      simp only [rows, mem_union, mem_sdiff]
      by_cases hx : x ∈ old <;> simp [hx]
    rw [eq]
    exact (card_union_le _ _).trans (Nat.add_le_add size price)
  · intro x y h
    rcases h with hp | hu
    · exact (covered x y hp).imp (mem_union_left _) (mem_union_left _)
    · exact (unseen x y hu).imp (mem_union_right _) (mem_union_right _)

/-- After taking successive differences, ordinary slot factors are nonnegative.
J can enforce distinct labels and any further exclusions. T indexes the
expanded monomials and their assignments of factors to slots. The coefficients
can have either sign and include all the special-label factors. -/
theorem dropRestriction {I V T : Type*} [Fintype I] [Fintype V] [Fintype T]
    [DecidableEq I] (J : Finset (I → V)) (c : T → ℝ) (f : T → I → V → ℝ)
    (nonneg : ∀ t i x, 0 ≤ f t i x) :
    |∑ a ∈ J, ∑ t, c t * ∏ i, f t i (a i)| ≤
      ∑ t, |c t| * ∏ i, ∑ x, f t i x := by
  rw [sum_comm]
  apply (abs_sum_le_sum_abs _ _).trans
  apply sum_le_sum
  intro t _
  have hp (a : I → V) : 0 ≤ ∏ i, f t i (a i) :=
    prod_nonneg fun i _ => nonneg t i (a i)
  rw [← mul_sum, abs_mul, abs_of_nonneg (sum_nonneg fun a _ => hp a)]
  apply mul_le_mul_of_nonneg_left _ (abs_nonneg _)
  rw [Fintype.prod_sum (κ := fun _ : I => V) (f t)]
  exact sum_le_sum_of_subset_of_nonneg (subset_univ J) fun a _ _ => hp a

#print axioms extendCover
#print axioms dropRestriction
end OrderingPeak
