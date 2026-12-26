import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Finset.Max
import Mathlib.Data.Finset.Powerset

/-! A large subcollection of independent supports. -/
namespace UnaryThree
open Finset
variable {ι α : Type*}

def separated (U : Finset ι) (D : ι → Finset α) : Prop :=
  ∀ i ∈ U, ∀ j ∈ U, i ≠ j → Disjoint (D i) (D j)

theorem packing [DecidableEq ι] [DecidableEq α]
    (S : Finset ι) (D : ι → Finset α) (r b : ℕ)
    (nonempty : ∀ i ∈ S, (D i).Nonempty)
    (width : ∀ i ∈ S, (D i).card ≤ r)
    (degree : ∀ v, (S.filter (fun i => v ∈ D i)).card ≤ b) :
    ∃ T ⊆ S, separated T D ∧ S.card ≤ T.card * r * b := by
  classical
  let good := S.powerset.filter (fun T => separated T D)
  have start : good.Nonempty := by
    refine ⟨∅, ?_⟩
    simp [good, separated]
  obtain ⟨T, hT, maximal⟩ := exists_max_image good card start
  have sub : T ⊆ S := mem_powerset.mp (mem_filter.mp hT).1
  have sep : separated T D := (mem_filter.mp hT).2
  refine ⟨T, sub, sep, ?_⟩
  let B := T.biUnion D
  have cover : ∀ i ∈ S, ∃ v ∈ B, v ∈ D i := by
    intro i hi
    by_cases hit : i ∈ T
    · obtain ⟨v, hv⟩ := nonempty i hi
      exact ⟨v, mem_biUnion.mpr ⟨i, hit, hv⟩, hv⟩
    by_contra miss
    have free : ∀ j ∈ T, Disjoint (D i) (D j) := by
      intro j hj
      apply disjoint_left.mpr
      intro v hv hv'
      exact miss ⟨_, mem_biUnion.mpr ⟨j, hj, hv'⟩, hv⟩
    have add : insert i T ∈ good := by
      refine mem_filter.mpr ⟨mem_powerset.mpr (insert_subset hi sub), ?_⟩
      intro j hj k hk ne
      rcases mem_insert.mp hj with rfl | hjT <;> rcases mem_insert.mp hk with rfl | hkT
      · exact (ne rfl).elim
      · exact free k hkT
      · exact (free j hjT).symm
      · exact sep j hjT k hkT ne
    exact (not_le_of_gt (card_lt_card (ssubset_insert hit))) (maximal _ add)
  let rows := fun v => S.filter (fun i => v ∈ D i)
  have incl : S ⊆ B.biUnion rows := by
    intro i hi
    obtain ⟨v, hv, hv'⟩ := cover i hi
    exact mem_biUnion.mpr ⟨v, hv, mem_filter.mpr ⟨hi, hv'⟩⟩
  have size : B.card ≤ T.card * r :=
    card_biUnion_le_card_mul _ _ _ (fun i hi => width _ (sub hi))
  exact (card_le_card incl).trans
    ((card_biUnion_le_card_mul B rows b (fun v _ => degree v)).trans
      (Nat.mul_le_mul_right b size))

-- A switch at j sets the boundary t to one iff t < j.
-- Only block j can violate under this completion.
theorem uniqueDrop (j i : ℕ) :
    (i < j ∧ ¬ (i+1 < j)) ↔ j = i+1 := by omega

-- A first or last satisfied block pins all the internal auxiliaries.
theorem ends (t length : ℕ) (lo : 1 ≤ t) (hi : t < length) :
    ¬ t < 1 ∧ t < length := by omega

#print axioms packing
#print axioms uniqueDrop
#print axioms ends
end UnaryThree
