import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.Basic
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Push

/-! A projected protocol extends to a canonical class. If each of a
finite family of such classes can be missed alone, a fractional
rectangle cover must pay at least the size of that family. -/

namespace ProjectedClasses
open Finset
variable {X Y Z J T R L I : Type}

def valid (P : X → Z → Prop) (Q : Y → Z → Prop)
    (ans rule : Y → Z → Bool) (x : X) : Prop :=
  ∀ y z, P x z → Q y z → rule y z = ans y z

theorem contains_projection (P : X → Z → Prop) (Q : Y → Z → Prop)
    (ans : Y → Z → Bool) (first : (J → X) → T)
    (second : T → J → Y → R) (read : R → J → Z → Bool)
    (exactness : ∀ u j y z, P (u j) z → Q y z →
      read (second (first u) j y) j z = ans y z)
    (t : T) (j : J) (x : X) (proj : ∃ u, first u = t ∧ u j = x) :
    valid P Q ans (fun y z => read (second t j y) j z) x := by
  obtain ⟨u, rfl, rfl⟩ := proj
  exact fun y z => exactness u j y z

theorem size_bound [Fintype L]
    (P : X → Z → Prop) (Q : Y → Z → Prop) (ans : Y → Z → Bool)
    (rule : L → Y → Z → Bool)
    (miss : ∀ i, ∃ x, ¬valid P Q ans (rule i) x ∧
      ∀ j, i ≠ j → valid P Q ans (rule j) x)
    (indices : Finset I) (weight : I → ℝ) (nonneg : ∀ i, 0 ≤ weight i)
    (hit : X → Z → Finset I)
    (inside : ∀ x z, hit x z ⊆ indices)
    (unit : ∀ x z, P x z → 1 ≤ ∑ i ∈ hit x z, weight i)
    (rect : ∀ x z x' z' i, i ∈ hit x z → i ∈ hit x' z' → P x z') :
    (Fintype.card L : ℝ) ≤ ∑ i ∈ indices, weight i := by
  classical
  choose x hx using miss
  have failure (i : L) : ∃ y z, P (x i) z ∧ Q y z ∧ rule i y z ≠ ans y z := by
    have bad := (hx i).1
    unfold valid at bad
    push_neg at bad
    exact bad
  choose y z wrong using failure
  let S (i : L) := hit (x i) (z i)
  have separated : Set.PairwiseDisjoint (↑(univ : Finset L)) S := by
    intro i _ j _ hij
    apply disjoint_left.mpr
    intro t ht ht'
    have cross := rect (x i) (z i) (x j) (z j) t ht ht'
    exact (wrong j).2.2 ((hx i).2 j hij (y j) (z j) cross (wrong j).2.1)
  have sub : univ.biUnion S ⊆ indices := by
    intro t ht
    obtain ⟨i, _, hi⟩ := mem_biUnion.mp ht
    exact inside (x i) (z i) hi
  calc
    (Fintype.card L : ℝ) = ∑ _i : L, (1 : ℝ) := by simp
    _ ≤ ∑ i : L, ∑ t ∈ S i, weight t :=
      sum_le_sum fun i _ => unit (x i) (z i) (wrong i).1
    _ = ∑ t ∈ univ.biUnion S, weight t := (sum_biUnion separated).symm
    _ ≤ ∑ t ∈ indices, weight t :=
      sum_le_sum_of_subset_of_nonneg sub fun i _ _ => nonneg i

#print axioms contains_projection
#print axioms size_bound
end ProjectedClasses
