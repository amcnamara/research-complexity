import Mathlib.Algebra.Order.Floor.Div
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.Ring

/-! Two steps of the two-coordinate comparison. No assumption that the boxes are disjoint. -/
namespace SupplierSquare
open Finset

/-- Slicing a cover twice, with the inner and outer ceilings both charged. -/
theorem slices {X I : Type} [Fintype X] [Fintype I] {k : ℕ} (pos : 0 < k)
    (A B : I → Finset X) (a : ∀ i, (A i).card ≤ k) (b : ∀ i, (B i).card ≤ k)
    (cover : ∀ x y, ∃ i, x ∈ A i ∧ y ∈ B i) :
    (Fintype.card X * (Fintype.card X ⌈/⌉ k)) ⌈/⌉ k ≤ Fintype.card I := by
  classical
  let J (x : X) := univ.filter fun i => x ∈ A i
  have layer (x : X) : Fintype.card X ⌈/⌉ k ≤ (J x).card := by
    apply (ceilDiv_le_iff_le_mul pos).mpr
    have full : univ ⊆ (J x).biUnion B := by
      intro y _
      obtain ⟨i, hx, hy⟩ := cover x y
      exact mem_biUnion.mpr ⟨i, mem_filter.mpr ⟨mem_univ _, hx⟩, hy⟩
    calc
      Fintype.card X = (univ : Finset X).card := card_univ.symm
      _ ≤ ((J x).biUnion B).card := card_le_card full
      _ ≤ ∑ i ∈ J x, (B i).card := card_biUnion_le
      _ ≤ ∑ _i ∈ J x, k := sum_le_sum fun i _ => b i
      _ = k * (J x).card := by simp [Nat.mul_comm]
  apply (ceilDiv_le_iff_le_mul pos).mpr
  calc
    _ = ∑ _x : X, Fintype.card X ⌈/⌉ k := by simp
    _ ≤ ∑ x : X, (J x).card := sum_le_sum fun x _ => layer x
    _ = ∑ x : X, ∑ i : I, if x ∈ A i then 1 else (0 : ℕ) := by simp [J]
    _ = ∑ i : I, (A i).card := by
      rw [sum_comm]
      simp
    _ ≤ ∑ _i : I, k := sum_le_sum fun i _ => a i
    _ = k * Fintype.card I := by simp [Nat.mul_comm]

/-- A square with lower corner (i, ai) covers the requested point, even across a wrap. -/
theorem cyclic {m a : ℕ} [NeZero m] (ha : 0 < a) (hm : m ≤ a * a)
    (x y : ZMod m) :
    ∃ i : ZMod m, (∃ j : ℕ, j < a ∧ x = i + j) ∧
      (∃ l : ℕ, l < a ∧ y = i * a + l) := by
  let z := x - ((a - 1 : ℕ) : ZMod m)
  let r := (y - z * a).val
  have hr : r < a * a := lt_of_lt_of_le (ZMod.val_lt _) hm
  have hd : r / a < a := (Nat.div_lt_iff_lt_mul ha).mpr hr
  refine ⟨z + ↑(r / a), ⟨a - 1 - r / a, lt_of_le_of_lt (Nat.sub_le _ _) (Nat.sub_lt ha (by decide)), ?_⟩, ⟨r % a, Nat.mod_lt r ha, ?_⟩⟩
  · rw [add_assoc, ← Nat.cast_add, Nat.add_sub_of_le (by omega : r / a ≤ a - 1)]
    exact (sub_add_cancel x _).symm
  · have eq : (r : ZMod m) = y - z * a := ZMod.natCast_zmod_val _
    calc
      y = z * a + (r : ZMod m) := by rw [eq]; ring
      _ = z * a + ↑(r % a + a * (r / a)) := by rw [Nat.mod_add_div]
      _ = _ := by push_cast; ring

#print axioms slices
#print axioms cyclic
end SupplierSquare
