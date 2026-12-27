import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Prod
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset

/-!
The local record in cut.md implies replay. This file assumes that implication
and proves the finite width bound even for unequal emission and coincident
diagonal outputs. The source restriction may be any identity submatrix.
-/

namespace TapeStream

open Finset

theorem combine {x y : List Bool} {i j e M : ℕ}
    (lx : x.length = M) (ly : y.length = M)
    (ei : i ≤ e) (ej : j ≤ e) (em : e ≤ M)
    (same : x.take e = y.take e)
    (total : (x.take i ++ y.drop j).length = M) :
    i = j ∧ x.take i ++ y.drop j = y := by
  rw [List.length_append, List.length_take, List.length_drop, lx, ly] at total
  have eq : i = j := by omega
  have first := congrArg (List.take i) same
  rw [List.take_take, List.take_take, min_eq_left ei] at first
  exact ⟨eq, by rw [first, eq, List.take_append_drop]⟩

/-- Count prefixes at a common cap. The emitted prefix lengths do not appear
in the image cardinality. The output on a mixed input must have length M. -/
theorem width {I R : Type} [DecidableEq R]
    (rows : Finset I) (record : I → R) (emit : I → ℕ)
    (out : I → I → List Bool) (yes : List Bool → Prop) (e M : ℕ)
    (cap : e ≤ M) (bounded : ∀ i ∈ rows, emit i ≤ e)
    (total : ∀ i ∈ rows, ∀ j ∈ rows, (out i j).length = M)
    (identity : ∀ i ∈ rows, ∀ j ∈ rows, yes (out i j) ↔ i = j)
    (replay : ∀ i ∈ rows, ∀ j ∈ rows, record i = record j →
      out i j = (out i i).take (emit i) ++ (out j j).drop (emit j)) :
    rows.card ≤ (rows.image (fun i => (out i i).take e)).card *
      (rows.image record).card := by
  rw [← card_product]
  refine card_le_card_of_injOn (fun i => ((out i i).take e, record i)) ?_ ?_
  · exact fun i hi => mem_product.mpr ⟨mem_image_of_mem _ hi, mem_image_of_mem _ hi⟩
  intro i hi j hj h
  obtain ⟨h₁, h₂⟩ := Prod.mk.inj h
  have mix := replay i hi j hj h₂
  have length := total i hi j hj
  rw [mix] at length
  have eq := (combine (total i hi i hi) (total j hj j hj)
    (bounded i hi) (bounded j hj) cap h₁ length).2
  apply (identity i hi j hj).mp
  rw [mix, eq]
  exact (identity j hj j hj).mpr rfl

/-- If a fast event at a fixed row and output is rare, a joint event
is still rare when each output and cut record identify the row. Think
of X as a row paired with a seed, and m as the number of seeds per row. -/
theorem joint {I X R Y : Type} [DecidableEq X] [DecidableEq I] [DecidableEq R]
    [DecidableEq Y] (fast : Finset X) (word : X → Y) (row : X → I)
    (record : X → R) (m d : ℕ)
    (rare : ∀ i y, #{x ∈ fast | row x = i ∧ word x = y} * 2 ^ d ≤ m)
    (unique : ∀ x ∈ fast, ∀ z ∈ fast, word x = word z →
      record x = record z → row x = row z) :
    fast.card * 2 ^ d ≤ (fast.image word).card * (fast.image record).card * m := by
  let pairs := fast.image word ×ˢ fast.image record
  let events := fun yr : Y × R =>
    fast.filter (fun x => word x = yr.1 ∧ record x = yr.2)
  have cover : fast ⊆ pairs.biUnion events := by
    intro x hx
    exact mem_biUnion.mpr ⟨(word x, record x),
      mem_product.mpr ⟨mem_image_of_mem _ hx, mem_image_of_mem _ hx⟩,
      mem_filter.mpr ⟨hx, rfl, rfl⟩⟩
  have cap (yr : Y × R) : (events yr).card * 2 ^ d ≤ m := by
    by_cases h : (events yr).Nonempty
    · obtain ⟨z, hz⟩ := h
      obtain ⟨hz', hzy, hzr⟩ := mem_filter.mp hz
      have sub : events yr ⊆ fast.filter (fun x => row x = row z ∧ word x = yr.1) := by
        intro x hx
        obtain ⟨hx', hxy, hxr⟩ := mem_filter.mp hx
        exact mem_filter.mpr ⟨hx', unique x hx' z hz' (hxy.trans hzy.symm)
          (hxr.trans hzr.symm), hxy⟩
      exact (Nat.mul_le_mul_right _ (card_le_card sub)).trans (rare (row z) yr.1)
    · simp [not_nonempty_iff_eq_empty.mp h]
  calc
    _ ≤ (∑ yr ∈ pairs, (events yr).card) * 2 ^ d :=
      Nat.mul_le_mul_right _ ((card_le_card cover).trans card_biUnion_le)
    _ = ∑ yr ∈ pairs, (events yr).card * 2 ^ d := sum_mul _ _ _
    _ ≤ ∑ _yr ∈ pairs, m := sum_le_sum (fun yr _ => cap yr)
    _ = _ := by simp [pairs, card_product]

#print axioms joint
#print axioms combine
#print axioms width

end TapeStream
