import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Fintype.Pi
import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace SeparateScores

variable {X I L : Type} [Fintype X] [Fintype I] [Fintype L]

/-- Applied to one word per distinct score. The auxiliary labels can
include all the output bits in the group and the agreement control. -/
theorem supportBound (u v : X → I → ℝ) (lab : X → L)
    (hu : ∀ x i, 0 ≤ u x i) (hv : ∀ x i, 0 ≤ v x i)
    (diag : ∀ x, ∑ i, u x i * v x i = 0)
    (off : ∀ x y, lab x = lab y → x ≠ y → 0 < ∑ i, u x i * v y i) :
    Fintype.card X ≤ Fintype.card L * 2 ^ Fintype.card I := by
  classical
  let enc : X → L × (I → Bool) := fun x => (lab x, fun i => decide (0 < u x i))
  have inj : Function.Injective enc := by
    intro x y eq
    by_contra ne
    have hlabel : lab x = lab y := congrArg Prod.fst eq
    have hsupp : ∀ i, decide (0 < u x i) = decide (0 < u y i) :=
      fun i => congrArg (fun p : L × (I → Bool) => p.2 i) eq
    have zero : ∑ i, u x i * v y i = 0 := by
      apply Finset.sum_eq_zero
      intro i _
      by_cases h : 0 < u x i
      · have hy : 0 < u y i := by
          have h' := hsupp i
          simpa [h] using h'
        have hle : u y i * v y i ≤ ∑ j, u y j * v y j :=
          Finset.single_le_sum (f := fun j => u y j * v y j)
            (fun j _ => mul_nonneg (hu y j) (hv y j)) (Finset.mem_univ i)
        rw [diag y] at hle
        have vz : v y i = 0 :=
          le_antisymm (le_of_not_gt fun hp => (not_lt_of_ge hle) (mul_pos hy hp)) (hv y i)
        rw [vz, mul_zero]
      · rw [le_antisymm (not_lt.mp h) (hu x i), zero_mul]
    exact (off x y hlabel ne).ne zero.symm
  simpa [Fintype.card_fun] using Fintype.card_le_of_injective enc inj

#print axioms supportBound
end SeparateScores
