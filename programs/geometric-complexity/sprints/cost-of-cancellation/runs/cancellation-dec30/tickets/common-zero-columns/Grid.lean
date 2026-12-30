import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace CommonZeroColumns

open Finset

/-- The four tested columns use one translate, which need not optimize here. -/
theorem tag (ordinary reference offset scale level other : ℝ) :
    (offset - (ordinary + scale * (level - other))) - (offset - ordinary)
      - (offset - reference) + (offset - reference) = scale * (other - level) := by
  ring

/-- A nonnegative contribution cannot hide at a tied sum. -/
theorem vanish {ι : Type} [Fintype ι] (a z : ι → ℝ)
    (ha : ∀ i, 0 ≤ a i) (hz : ∀ i, 0 ≤ z i)
    (eq : ∑ i, a i * z i = 0) (i : ι) (hi : 0 < a i) : z i = 0 := by
  have h : a i * z i ≤ ∑ j, a j * z j :=
    single_le_sum (f := fun j => a j * z j)
      (fun j _ => mul_nonneg (ha j) (hz j)) (mem_univ i)
  rw [eq] at h
  exact le_antisymm (le_of_mul_le_mul_left (by simpa using h : a i * z i ≤ a i * 0) hi) (hz i)

/-- The active coordinates of a tied array annihilate the difference separately. -/
theorem corners {ι : Type} [Fintype ι] (a : ι → ℝ) (z : Bool → Bool → ι → ℝ)
    (ha : ∀ i, 0 ≤ a i) (hz : ∀ s t i, 0 ≤ z s t i)
    (ties : ∀ s t, ∑ i, a i * z s t i = 0) (i : ι) (hi : 0 < a i) :
    z true true i - z true false i - z false true i + z false false i = 0 := by
  have h (s t : Bool) := vanish a (z s t) ha (hz s t) (ties s t) i hi
  simp [h]

/-- Equality of the recorded basis, given its spanning implication, decodes each cell. -/
theorem decode {ι : Type} [Fintype ι] (a u : ι → ℝ) (B : Finset ι)
    (ha : ∀ i, 0 ≤ a i) (zero : ∀ i ∈ B, u i = 0)
    (spans : (∀ i ∈ B, u i = 0) → ∀ i, 0 < a i → u i = 0)
    (step first second : ℝ) (pos : 0 < step)
    (score : ∑ i, a i * u i = step * (second - first)) : second = first := by
  have e : ∑ i, a i * u i = 0 := by
    apply sum_eq_zero
    intro i _
    rcases (ha i).eq_or_lt with he | hi
    · rw [← he, zero_mul]
    · rw [spans zero i hi, mul_zero]
  exact sub_eq_zero.mp ((mul_eq_zero.mp (score.symm.trans e)).resolve_left pos.ne')

/-- Charge the same slot at most its measured multiplicity. -/
theorem reuse {ι κ : Type} [Fintype ι] [Fintype κ]
    (mark : ι → κ → ℕ) (L R : ℕ)
    (lo : ∀ i, L ≤ ∑ j, mark i j)
    (hi : ∀ j, ∑ i, mark i j ≤ R) :
    Fintype.card ι * L ≤ Fintype.card κ * R := by
  have a : ∑ _i : ι, L ≤ ∑ i, ∑ j, mark i j := sum_le_sum (fun i _ => lo i)
  have b : ∑ j, ∑ i, mark i j ≤ ∑ _j : κ, R := sum_le_sum (fun j _ => hi j)
  rw [sum_comm] at a
  simpa using a.trans b

end CommonZeroColumns

#print axioms CommonZeroColumns.tag
#print axioms CommonZeroColumns.vanish
#print axioms CommonZeroColumns.corners
#print axioms CommonZeroColumns.decode
#print axioms CommonZeroColumns.reuse
