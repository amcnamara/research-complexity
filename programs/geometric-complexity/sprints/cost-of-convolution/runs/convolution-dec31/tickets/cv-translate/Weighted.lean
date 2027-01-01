import ExitRows

/- Structural implication for a fixed family of weighted tests. The
   sunflower theorem, the facet geometry and the two-choice counting
   estimate are separate inputs, as detailed in weighted.md. -/

namespace WeightedExits
open Finset

variable {α : Type} [DecidableEq α] {j b : ℕ}

/-- If a uniform family of equal total weight forms a sunflower,
    the petal weights coincide and are strictly positive. -/
theorem petals (E : Fin j → Finset α) (core : Finset α) (gap : α → ℤ)
    (positive : ∀ x, 0 < gap x) (C : ℤ) (seed : Fin j)
    (strict : ∀ i, core ⊂ E i)
    (cross : ∀ i l, i ≠ l → E i ∩ E l = core)
    (eq : ∀ i, ∑ x ∈ E i, gap x = C) :
    ∃ d : ℤ, 0 < d ∧ (∀ i, ∑ x ∈ E i \ core, gap x = d) ∧
      (∀ i l, i ≠ l → Disjoint (E i \ core) (E l \ core)) := by
  let d := C - ∑ x ∈ core, gap x
  have value (i) : ∑ x ∈ E i \ core, gap x = d := by
    rw [sum_sdiff_eq_sub (strict i).1, eq i]
  refine ⟨d, ?_, value, ?_⟩
  · obtain ⟨x, hx⟩ := sdiff_nonempty.mpr (strict seed).2
    rw [← value seed]
    exact (positive x).trans_le
      (single_le_sum (f := gap) (fun y _ => (positive y).le) hx)
  · intro i l ne
    rw [disjoint_left]
    intro x hx hy
    exact (mem_sdiff.mp hx).2 ((cross i l ne) ▸
      mem_inter.mpr ⟨(mem_sdiff.mp hx).1, (mem_sdiff.mp hy).1⟩ : x ∈ core)

variable (P : Fin j → Finset α) (lo gap : α → ℤ)
  (w : Finset (Fin j) → α → ℤ) (d : ℤ)

/-- The offset is fixed once per column, for all test rows. -/
def total (A X : Finset (Fin j)) : ℤ :=
  (∑ x ∈ X.biUnion P, w A x) - ((∑ x ∈ X.biUnion P, lo x) + d)

theorem common_column
    (apart : ∀ i l, i ≠ l → Disjoint (P i) (P l))
    (amount : ∀ i, ∑ x ∈ P i, gap x = d)
    (choice : ∀ A i, ∀ x ∈ P i, w A x = lo x + if i ∈ A then gap x else 0)
    (A X : Finset (Fin j)) :
    total P lo w d A X = ((A ∩ X).card : ℤ) * d - d := by
  have pd : (X : Set (Fin j)).PairwiseDisjoint P := fun i _ l _ ne => apart i l ne
  unfold total
  rw [← sub_sub, ← sum_sub_distrib, sum_biUnion pd]
  have part (i) : ∑ x ∈ P i, (w A x - lo x) = if i ∈ A then d else 0 := by
    by_cases hi : i ∈ A
    · rw [if_pos hi, ← amount i]
      exact sum_congr rfl fun x hx => by simp [choice A i x hx, hi]
    · rw [if_neg hi]
      exact sum_eq_zero fun x hx => by simp [choice A i x hx, hi]
  simp_rw [part]
  rw [sum_ite_mem X A (fun _ => d), sum_const, inter_comm]
  simp

/-- Any rectangles accounting for the nonzero quadratic slacks on the
    selected columns obey the disjointness bound. No optimizer is computed. -/
theorem price
    (apart : ∀ i l, i ≠ l → Disjoint (P i) (P l))
    (amount : ∀ i, ∑ x ∈ P i, gap x = d)
    (choice : ∀ A i, ∀ x ∈ P i, w A x = lo x + if i ∈ A then gap x else 0)
    (pos : 0 < d) (L R : Fin b → Finset (Fin j) → Prop)
    (rectangles : ∀ A X, (total P lo w d A X * (total P lo w d A X - 1) ≠ 0)
       ↔ ∃ r, L r A ∧ R r X) :
    3 ^ j ≤ b * 2 ^ j := by
  have cover : ExitRows.Covered (univ : Finset (Finset (Fin j))) b := by
    refine ⟨L, R, ?_⟩
    intro A _ X
    have e := common_column P lo gap w d apart amount choice A X
    constructor
    · intro ha
      rw [disjoint_iff_inter_eq_empty.mp ha] at e
      apply (rectangles A X).mp
      simp only [e, card_empty, Nat.cast_zero, zero_mul, zero_sub]
      exact mul_ne_zero (by omega) (by omega)
    · intro i hl hr he
      have nz := (rectangles A X).mpr ⟨i, hl, hr⟩
      simp [e, he] at nz
  simpa using ExitRows.trace_bound (s := univ) cover Finset.univ_shatters

#print axioms petals
#print axioms common_column
#print axioms price
end WeightedExits
