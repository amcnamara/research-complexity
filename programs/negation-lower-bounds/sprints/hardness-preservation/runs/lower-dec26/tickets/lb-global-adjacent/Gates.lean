import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace AdjacentGates
open Finset

/-- If each input's two lists of contributions admit their own
    order-preserving pairing, passing everywhere on the first list
    and failing everywhere on the second list is impossible. The
    weights are absorbed into the nonnegative integer entries. -/
theorem threshold {I X : Type} [Fintype I] [Fintype X] [Nonempty X]
    (a b : I → X → ℕ) (t : ℕ)
    (pair : ∀ i, ∃ e : X ≃ X, ∀ x, a i x ≤ b i (e x))
    (yes : ∀ x, t ≤ ∑ i, a i x)
    (no : ∀ x, ∑ i, b i x < t) : False := by
  have h : ∑ _x : X, t ≤ ∑ x, ∑ i, b i x := by
    calc
      ∑ _x : X, t ≤ ∑ x, ∑ i, a i x := sum_le_sum fun x _ => yes x
      _ = ∑ i, ∑ x, a i x := sum_comm
      _ ≤ ∑ i, ∑ x, b i x := by
        apply sum_le_sum
        intro i _
        obtain ⟨e, he⟩ := pair i
        calc
          ∑ x, a i x ≤ ∑ x, b i (e x) := sum_le_sum fun x _ => he x
          _ = ∑ x, b i x := Fintype.sum_equiv e _ _ (fun _ => rfl)
      _ = ∑ x, ∑ i, b i x := sum_comm
  exact (not_lt_of_ge h) (sum_lt_sum_of_nonempty univ_nonempty fun x _ => no x)

/-- For the relation "swapping these labels fixes the table", the
    two known supports can share a spare point for conjugation. -/
theorem intersect {V : Type} [DecidableEq V] (S T : Finset V)
    (z : V) (hz : z ∉ S ∪ T)
    (R : V → V → Prop) (join : ∀ x y w, R x w → R y w → R x y)
    (hs : ∀ x y, x ∉ S → y ∉ S → R x y)
    (ht : ∀ x y, x ∉ T → y ∉ T → R x y) :
    ∀ x y, x ∉ S ∩ T → y ∉ S ∩ T → R x y := by
  have aux : ∀ x, x ∉ S ∩ T → R x z := by
    intro x hx
    by_cases h : x ∈ S
    · exact ht x z (fun h' => hx (mem_inter.mpr ⟨h,h'⟩))
        (fun h' => hz (mem_union.mpr (Or.inr h')))
    · exact hs x z h (fun h' => hz (mem_union.mpr (Or.inl h')))
  exact fun x y hx hy => join x y z (aux x hx) (aux y hy)

/-- Count the external arguments of a subgraph of binary gates when
    every internal gate other than the root has an internal use. -/
theorem boundary (g internal incoming : ℕ) (uses : g ≤ internal + 1)
    (arity : incoming + internal ≤ 2*g) : incoming ≤ g+1 := by omega

#print axioms threshold
#print axioms intersect
#print axioms boundary
end AdjacentGates
