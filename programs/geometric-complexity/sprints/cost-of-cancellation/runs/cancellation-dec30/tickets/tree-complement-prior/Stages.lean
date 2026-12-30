import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Real.Basic

namespace TreeStages

variable {I J O K : Type} [LinearOrder I] [Fintype I] [Fintype J] [Fintype K]

/-- For column i, prefix i' is tight whenever i' ≤ i. A nonzero
    contrast of the four test rows detects only orbits seeing a
    marked pair. For a detected index the earlier prefix coefficients
    equal the "apart" values, and this value differs at stage i from
    that index's tight "together" coefficient. Such an index has at
    least K distinct translates, all in the same orbit. -/
theorem count (col : I → J → ℝ) (initial : I → I → J → ℝ)
    (delta : I → J → ℝ) (orb : J → O) (apart : I → O → ℝ)
    (copies : J → K → J)
    (nonneg : ∀ i l j, 0 ≤ initial i l j * col i j)
    (tight : ∀ i l, l ≤ i → ∑ j, initial i l j * col i j = 0)
    (signal : ∀ i, ∑ j, delta i j * col i j ≠ 0)
    (detect : ∀ i j, delta i j ≠ 0 →
      (∀ l, l < i → initial i l j = apart l (orb j)) ∧
      initial i i j ≠ apart i (orb j) ∧
      Function.Injective (copies j) ∧ ∀ k, orb (copies j k) = orb j) :
    Fintype.card I * Fintype.card K ≤ Fintype.card J := by
  have pick (i : I) : ∃ j, delta i j ≠ 0 ∧ col i j ≠ 0 := by
    by_contra h
    apply signal i
    apply Finset.sum_eq_zero
    intro j _
    by_cases hd : delta i j = 0
    · rw [hd, zero_mul]
    · have hc : col i j = 0 := by
        by_contra hne
        exact h ⟨j, hd, hne⟩
      rw [hc, mul_zero]
  choose a da ca using pick
  have info (i : I) := detect i (a i) (da i)
  have vanish (i l : I) (hl : l ≤ i) : initial i l (a i) = 0 := by
    have le : initial i l (a i) * col i (a i) ≤ ∑ j, initial i l j * col i j :=
      Finset.single_le_sum (f := fun j => initial i l j * col i j)
        (fun j _ => nonneg i l j) (Finset.mem_univ _)
    rw [tight i l hl] at le
    exact (mul_eq_zero.mp (le_antisymm le (nonneg i l (a i)))).resolve_right (ca i)
  have separate (l i : I) (hl : l < i) : orb (a l) ≠ orb (a i) := by
    intro heq
    apply (info l).2.1
    rw [heq, ← (info i).1 l hl, vanish l l le_rfl, vanish i l hl.le]
  have inj : Function.Injective (fun p : I × K => copies (a p.1) p.2) := by
    rintro ⟨i, u⟩ ⟨l, v⟩ h
    change copies (a i) u = copies (a l) v at h
    have ho := congrArg orb h
    rw [(info i).2.2.2 u, (info l).2.2.2 v] at ho
    have same : i = l := by
      rcases lt_trichotomy i l with lt | eq | gt
      · exact (separate i l lt ho).elim
      · exact eq
      · exact (separate l i gt ho.symm).elim
    subst l
    rw [(info i).2.2.1 h]
  rw [← Fintype.card_prod]
  exact Fintype.card_le_of_injective _ inj

#print axioms count

end TreeStages
