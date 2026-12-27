import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! The positive repair once a family of signed columns has been selected.
The coefficient bound, maximum-volume selection and affine shell identity
are hypotheses, not asserted by these lemmas. -/

namespace ShiftRepair
variable {I X Y : Type} [Fintype I]

theorem paid (first : I) (c : Y → I → ℝ) (a : I → X → ℝ)
    (δ L : ℝ) (bound : ∀ y, (∑ i, |c y i|) ≤ L)
    (small : ∀ i x, |a i x| ≤ δ) :
    (∀ i x, 0 ≤ δ + a i x ∧ 0 ≤ δ - a i x) ∧
    ∃ plus minus : Y → I → ℝ, (∀ y i, 0 ≤ plus y i ∧ 0 ≤ minus y i) ∧
      ∀ y x, (∑ i, ((δ + a i x) * plus y i + (δ - a i x) * minus y i)) =
        δ * L + ∑ i, a i x * c y i := by
  classical
  let mass (y : Y) (i : I) := |c y i| + if i = first then L - ∑ j, |c y j| else 0
  have hm (y : Y) (i : I) : |c y i| ≤ mass y i := by
    unfold mass
    split
    · exact le_add_of_nonneg_right (sub_nonneg.mpr (bound y))
    · simp
  have hs (y : Y) : ∑ i, mass y i = L := by
    simp [mass, Finset.sum_add_distrib]
  constructor
  · intro i x
    constructor <;> linarith [(abs_le.mp (small i x)).1, (abs_le.mp (small i x)).2]
  refine ⟨fun y i => (mass y i + c y i) / 2, fun y i => (mass y i - c y i) / 2, ?_, ?_⟩
  · intro y i
    change 0 ≤ (mass y i + c y i) / 2 ∧ 0 ≤ (mass y i - c y i) / 2
    refine ⟨div_nonneg ?_ zero_le_two, div_nonneg ?_ zero_le_two⟩
    · exact neg_le_iff_add_nonneg.mp ((neg_le_abs _).trans (hm y i))
    · exact sub_nonneg.mpr (abs_le.mp (hm y i)).2
  · intro y x
    calc
      _ = ∑ i, (δ * mass y i + a i x * c y i) := by
        apply Finset.sum_congr rfl
        intro i _
        ring
      _ = _ := by rw [Finset.sum_add_distrib, ← Finset.mul_sum, hs]

/-- In the application, m is the largest odd distance. S sums the m
single-flip values and far denotes the value after all m flips. -/
theorem excluded (m ε δ S far atWord : ℝ) (many : 1 < m)
    (shell : (m - 1) * atWord = S - far)
    (close : S ≤ m * (1 - ε + δ)) (distant : m - ε - δ ≤ far)
    (budget : (m + 1) * δ < (m - 1) * ε) : atWord < 0 := by
  by_contra! h
  have hpos := mul_nonneg (sub_nonneg.mpr many.le) h
  linarith

#print axioms paid
#print axioms excluded
end ShiftRepair
