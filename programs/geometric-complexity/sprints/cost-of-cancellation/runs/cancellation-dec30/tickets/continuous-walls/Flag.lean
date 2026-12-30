import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Finset.Card
import Mathlib.Tactic.Linarith

namespace ContinuousWalls

/-- Price evaluation by active multipliers. Terms outside the parent
support and terms annihilating the child difference can be dropped. -/
theorem release {ι : Type*} [DecidableEq ι] (all parent child : Finset ι)
    (sub : parent ⊆ all) (c a : ι → ℝ) (loss : ℝ)
    (outside : ∀ i ∈ all, i ∉ parent → c i = 0)
    (tight : ∀ i ∈ child, a i = 0)
    (h : (∑ i ∈ all, c i * a i) = loss) :
    (∑ i ∈ parent \ child, c i * a i) = loss := by
  rw [← h]
  apply Finset.sum_subset (Finset.Subset.trans Finset.sdiff_subset sub)
  intro i hi he
  by_cases hp : i ∈ parent
  · have hc : i ∈ child := by
      by_contra hn
      exact he (Finset.mem_sdiff.mpr ⟨hp, hn⟩)
    rw [tight i hc, mul_zero]
  · rw [outside i hi hp, zero_mul]

/-- Two releases along the same descending chain have no common row. -/
theorem disjointRelease {ι : Type*} [DecidableEq ι] (a b c d : Finset ι)
    (bc : c ⊆ b) : Disjoint (a \ b) (c \ d) := by
  apply Finset.disjoint_left.mpr
  intro i hi hj
  exact (Finset.mem_sdiff.mp hi).2 (bc (Finset.mem_sdiff.mp hj).1)

/-- If every one of q directions is visible at t/32 or more steps,
there are at least t/64 steps serving q/64 or more directions. -/
theorem manySteps {ι : Type*} (s : Finset ι) (load : ι → ℝ) (q : ℝ)
    (hq : 0 < q) (cap : ∀ i ∈ s, load i ≤ q)
    (h : (s.card : ℝ) * q / 32 ≤ ∑ i ∈ s, load i) :
    (s.card : ℝ) / 64 ≤ (s.filter fun i => q/64 ≤ load i).card := by
  let t := s.filter fun i => q/64 ≤ load i
  have aux : (∑ i ∈ s, load i) ≤
      ∑ i ∈ s, ((if q/64 ≤ load i then q else 0) + q/64) := by
    refine Finset.sum_le_sum fun i hi => ?_
    split
    · linarith [cap i hi]
    · linarith
  rw [Finset.sum_add_distrib, ← Finset.sum_filter, Finset.sum_const,
      Finset.sum_const, nsmul_eq_mul, nsmul_eq_mul] at aux
  change (s.card : ℝ) / 64 ≤ (t.card : ℝ)
  apply le_of_mul_le_mul_right _ hq
  dsimp [t]
  linarith

#print axioms release
#print axioms disjointRelease
#print axioms manySteps

end ContinuousWalls
