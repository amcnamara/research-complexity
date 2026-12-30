import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic

/-! Finite row counts and dual support for the overlap test.
The geometric witnesses and network are hypotheses of these lemmas. -/

namespace OverlappingBases
open Finset

variable {ι G V : Type*} [DecidableEq ι] [Fintype G]

/-- Charge a set of original indices in each test.  The indices charged more
than once are bounded by the given congestion, even if the tests overlap. -/
theorem countLabels {T : Type*} [Fintype T] (used : T → Finset ι)
    (labels : Finset ι) (h : ∀ i, used i ⊆ labels)
    (r : ℕ) (hr : ∀ j ∈ labels, #{i | j ∈ used i} ≤ r) :
    ∑ i, #(used i) ≤ #labels * r := by
  calc
    _ = ∑ i, ∑ j ∈ labels, if j ∈ used i then 1 else 0 := by
      apply sum_congr rfl
      intro i _
      have eq : {j ∈ labels | j ∈ used i} = used i := by
        ext j
        exact mem_filter.trans (and_iff_right_of_imp (fun a => h i a))
      rw [← sum_filter, eq, sum_const, smul_eq_mul, mul_one]
    _ = ∑ j ∈ labels, #{i | j ∈ used i} := by
      rw [sum_comm]
      apply sum_congr rfl
      intro j _
      rw [← sum_filter, sum_const, smul_eq_mul, mul_one]
    _ ≤ ∑ _j ∈ labels, r := sum_le_sum hr
    _ = _ := by rw [sum_const, smul_eq_mul]

/-- The chosen comparator slacks have positive coefficients in every
nonnegative representation. Each excluded row has its own tight price
witness on which that slack is positive. -/
theorem forced [Fintype ι] [AddCommGroup V] [Module ℝ V]
    (a : ι → V) (price : V) (selected : Set ι)
    (blocker : ∀ i ∉ selected, ∃ p : V →ₗ[ℝ] ℝ,
      (∀ j, 0 ≤ p (a j)) ∧ 0 < p (a i) ∧ p price = 0)
    (coord : ι → V →ₗ[ℝ] ℝ)
    (read : ∀ i ∈ selected, 0 < coord i price)
    (off : ∀ i ∈ selected, ∀ j ∈ selected, j ≠ i → coord i (a j) = 0)
    (B : Finset ι) (x : ι → ℝ) (hx : ∀ i, 0 ≤ x i)
    (support : ∀ i ∉ B, x i = 0)
    (eq : ∑ i, x i • a i = price) :
    selected ⊆ (B : Set ι) := by
  have vanish : ∀ j ∉ selected, x j = 0 := by
    intro j hj
    obtain ⟨p, nn, pos, zero⟩ := blocker j hj
    have val : ∑ i, x i * p (a i) = 0 := by
      simpa only [map_sum, map_smul, smul_eq_mul, zero] using congrArg p eq
    by_contra neq
    have gt : 0 < ∑ i, x i * p (a i) :=
      sum_pos' (fun i _ => mul_nonneg (hx i) (nn i))
        ⟨j, mem_univ j, mul_pos ((hx j).lt_of_ne (Ne.symm neq)) pos⟩
    exact (ne_of_gt gt) val
  intro i hi
  by_contra miss
  have val : coord i price = 0 := by
    rw [← eq, map_sum]
    apply sum_eq_zero
    intro j _
    by_cases hj : j ∈ selected
    · by_cases e : j = i
      · rw [e, support i miss, zero_smul, map_zero]
      · rw [map_smul, off i hi j hj e, smul_zero]
    · rw [vanish j hj, zero_smul, map_zero]
  exact (ne_of_gt (read i hi)) val

/-- For the second order, every changed decision either spends an extra
slot of the first certificate or a new row of the second. -/
theorem changes (side : G × Bool → ι) (inj : Function.Injective side)
    (first second : G → Bool) (B C : Finset ι)
    (hb : ∀ g, side (g, first g) ∈ B)
    (hc : ∀ g, side (g, second g) ∈ C) :
    Fintype.card G + #{g | first g ≠ second g} ≤ #B + #(C \ B) := by
  let A := univ.image fun g => side (g, first g)
  let E := {g | first g ≠ second g}.toFinset.image fun g => side (g, second g)
  have a : #A = Fintype.card G := by
    exact (card_image_of_injective _ (fun _ _ e => congrArg Prod.fst (inj e))).trans
      card_univ
  have e : #E = #{g | first g ≠ second g} := by
    simp only [E, Set.toFinset_setOf]
    exact card_image_of_injective _ (fun _ _ h => congrArg Prod.fst (inj h))
  have dis : Disjoint A E := by
    apply disjoint_left.mpr
    intro j ha he
    obtain ⟨g, _, rfl⟩ := mem_image.mp ha
    obtain ⟨k, hk, same⟩ := mem_image.mp he
    have pair := inj same
    have kg : k = g := congrArg Prod.fst pair
    subst k
    exact (Set.mem_toFinset.mp hk) (congrArg Prod.snd pair.symm)
  have sub : A ∪ E ⊆ B ∪ (C \ B) := by
    intro j hj
    rcases mem_union.mp hj with ha|he
    · obtain ⟨g, _, rfl⟩ := mem_image.mp ha
      exact mem_union_left _ (hb g)
    · obtain ⟨g, _, rfl⟩ := mem_image.mp he
      by_cases b : side (g, second g) ∈ B
      · exact mem_union_left _ b
      · exact mem_union_right _ (mem_sdiff.mpr ⟨hc g, b⟩)
  rw [← a, ← e, ← card_union_of_disjoint dis]
  exact (card_le_card sub).trans (card_union_le _ _)

#print axioms countLabels
#print axioms forced
#print axioms changes
end OverlappingBases
