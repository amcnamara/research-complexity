import Mathlib.LinearAlgebra.Vandermonde
import Mathlib.Data.Fintype.EquivFin

/- The local implication for one slab. No claims about how a one-head
   machine computes or exposes the observations are built into the field. -/
namespace Balance

/-- The anchored outward cursor determines the offset. -/
theorem cursor {anchor v w : ℕ} (h : anchor + v = anchor + w) : v = w :=
  Nat.add_left_cancel h

/-- It also suffices to know the single far advance of each window. -/
theorem far {R : ℕ} (v w : Fin R)
    (h : ∀ j : Fin R, j = v ↔ j = w) : v = w :=
  (h v).mp rfl

variable {F A C : Type} [Field F] [Fintype A]

/-- Restrict the observed differences to a specified small set of rows.
    Full moments are taken before any rows are removed. -/
theorem equal_rows {p : ℕ} (nodes : A → F) (distinct : Function.Injective nodes)
    (x y : A → C → F) (s : Finset A) (size : s.card ≤ p)
    (away : ∀ a, a ∉ s → x a = y a)
    (moments : ∀ c (j : ℕ), j < p →
       (∑ a, x a c * nodes a ^ j) = ∑ a, y a c * nodes a ^ j) : x = y := by
  classical
  let e : Fin s.card ≃ ↥s := s.equivFin.symm
  let a : Fin s.card → A := fun z => (e z).val
  have inj : Function.Injective a := by
    intro u v h
    exact e.injective (Subtype.ext h)
  funext r c
  by_cases hr : r ∈ s
  · let v : Fin s.card → F := fun z => x (a z) c - y (a z) c
    have hv : v = 0 := by
      apply Matrix.eq_zero_of_forall_pow_sum_mul_pow_eq_zero (distinct.comp inj)
      intro j
      let f : A → F := fun r => (x r c - y r c) * nodes r ^ j.val
      calc
        _ = ∑ r ∈ s, f r := by
          apply Finset.sum_bij (fun z _ => a z)
          · exact fun z _ => (e z).property
          · exact fun _ _ _ _ h => inj h
          · intro r h
            refine ⟨e.symm ⟨r,h⟩, Finset.mem_univ _, ?_⟩
            simp [a]
          · intro z _
            rfl
        _ = ∑ r, f r := by
          apply Finset.sum_subset (Finset.subset_univ _)
          intro r _ h
          simp [f, away r h]
        _ = 0 := by
          simp only [f, sub_mul, Finset.sum_sub_distrib]
          exact sub_eq_zero.mpr (moments c j.val (lt_of_lt_of_le j.isLt size))
    have h := congrFun hv (e.symm ⟨r,hr⟩)
    simpa [v, a, sub_eq_zero] using h
  · exact congrFun (away r hr) c

/-- A factor covered by a small union of separator tiles cannot change
    this slab if the checker keeps all its moments. -/
theorem tile_union {p b r : ℕ} (tiles : Fin b → Finset A)
    (capacity : ∀ t, (tiles t).card ≤ r) (budget : b * r ≤ p)
    (nodes : A → F) (distinct : Function.Injective nodes)
    (x y : A → C → F) (outside : ∀ a, (∀ t, a ∉ tiles t) → x a = y a)
    (moments : ∀ c (j : ℕ), j < p →
       (∑ a, x a c * nodes a ^ j) = ∑ a, y a c * nodes a ^ j) : x = y := by
  classical
  refine equal_rows nodes distinct x y (Finset.univ.biUnion tiles) ?_ ?_ moments
  · calc
      _ ≤ ∑ t, (tiles t).card := Finset.card_biUnion_le
      _ ≤ ∑ _ : Fin b, r := Finset.sum_le_sum fun t _ => capacity t
      _ = b * r := by simp
      _ ≤ p := budget
  · intro a h
    exact outside a (by simpa using h)

#print axioms cursor
#print axioms far
#print axioms equal_rows
#print axioms tile_union

end Balance
