import Mathlib.Data.Finset.Card
import Mathlib.Data.Fintype.Card
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

namespace OrbitCells
open Finset

/-- On a known count the threshold on all the *other* entries
    recovers a complement on the two promised orbits. -/
theorem omission (c others bit : ℕ) (sum : others + bit = c) :
    c ≤ others ↔ bit = 0 := by
  rw [← sum]
  omega

theorem bad_levels {I : Type} [Fintype I] (a b : I → ℕ) (d : ℕ)
    (order : ∀ i, a i ≤ b i)
    (total : ∑ i, b i = ∑ i, a i + 2 * d) :
    (univ.filter (fun i => a i < b i)).card ≤ 2 * d := by
  let S := univ.filter (fun i => a i < b i)
  have h : ∑ i ∈ S, 1 ≤ ∑ i, (b i - a i) := by
    apply le_trans (b := ∑ i ∈ S, (b i - a i))
    · apply sum_le_sum
      intro i hi
      have h' : a i < b i := (mem_filter.mp hi).2
      omega
    · exact sum_le_sum_of_subset (subset_univ S)
  have sub : ∑ i, (b i - a i) + ∑ i, a i = ∑ i, b i := by
    rw [← sum_add_distrib]
    apply sum_congr rfl
    exact fun i _ => Nat.sub_add_cancel (order i)
  have hc : S.card ≤ ∑ i, (b i - a i) := by simpa using h
  change S.card ≤ 2*d
  omega

/-- Only pairs in masked cells are removed. Mark the endpoints of
    the removed pairs needed in the particular source clique. -/
theorem transfer {V W : Type} (f : V → W) (C : V → Prop)
    (A M : V → V → Prop) (mark : V → Prop)
    (B : W → W → Prop) (chosen : W → Prop)
    (inj : Function.Injective f)
    (cl : ∀ i j, C i → C j → i ≠ j → A i j)
    (ends : ∀ i j, C i → C j → i ≠ j → M i j → mark i ∧ mark j)
    (mapped : ∀ i, mark i → chosen (f i))
    (seen : ∀ i j, A i j → ¬M i j → B (f i) (f j))
    (tested : ∀ u v, chosen u → chosen v → u ≠ v → B u v) :
    ∀ i j, C i → C j → i ≠ j → B (f i) (f j) := by
  intro i j hi hj ne
  by_cases h : M i j
  · have hm := ends i j hi hj ne h
    exact tested _ _ (mapped _ hm.1) (mapped _ hm.2) (inj.ne ne)
  · exact seen i j (cl i j hi hj ne) h

#print axioms omission
#print axioms bad_levels
#print axioms transfer
end OrbitCells
