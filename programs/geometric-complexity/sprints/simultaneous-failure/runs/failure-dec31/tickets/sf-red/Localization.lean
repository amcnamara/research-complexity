import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace FailureRed

variable {I J : Type*} [Fintype I] [Fintype J]

/-- Once the nonzero coefficients have the prescribed magnitudes, the
    two incident sums distinguish a possible center from a leaf. -/
theorem incidence (r c d : ℝ) :
    let b := 2*c*(2*d-r+1)
    b + 2*(-r*c+c) = 4*c*(d-r+1) ∧ b + 2*r*c - 6*c = 4*c*(d-1) := by
  dsimp
  constructor <;> ring

/-- Each factor row has a common debit for each of its incident tests. -/
theorem expand (u r v : I → ℝ) (d : J → ℝ) (A : J → I → ℝ)
    (split : ∀ i, u i = r i + ∑ j, d j * A j i) :
    ∑ i, u i * v i = (∑ i, r i * v i) + ∑ j, d j * ∑ i, A j i * v i := by
  simp_rw [split, add_mul, Finset.sum_mul, Finset.sum_add_distrib, mul_assoc]
  congr 1
  rw [Finset.sum_comm]
  simp_rw [Finset.mul_sum]

/-- The strict choice gives the same slack, entry by entry. -/
theorem reallocate (u r v : I → ℝ) (d : J → ℝ) (A : J → I → ℝ)
    (eps : ℝ) (split : ∀ i, u i = r i + ∑ j, d j * A j i)
    (budget : ∑ j, d j = eps * ∑ i, u i) :
    (∑ i, r i * (v i + eps/8)) +
      (∑ j, d j * ((∑ i, A j i * (v i + eps/8)) - 1/8)) =
        ∑ i, u i * v i := by
  simp only [mul_sub, Finset.sum_sub_distrib]
  rw [← add_sub_assoc, ← expand u r (fun i => v i + eps/8) d A split]
  simp only [mul_add, Finset.sum_add_distrib, ← Finset.sum_mul, budget]
  ring

theorem strict (v : I → ℝ) (a : I → ℝ) (eps : ℝ)
    (hv : ∀ i, 0 ≤ v i) (ha : ∀ i, 0 ≤ a i) (he : 0 < eps)
    (hit : ∃ i, a i = 1 ∧ 1/4 ≤ v i) :
    (∀ i, 0 < v i + eps/8) ∧ 0 < (∑ i, a i * (v i + eps/8)) - 1/8 := by
  have hp : ∀ i, 0 < v i + eps/8 := fun i => by linarith [hv i]
  refine ⟨hp, ?_⟩
  obtain ⟨i, hi, vi⟩ := hit
  have h := Finset.single_le_sum (f := fun k => a k * (v k + eps/8))
    (fun k _ => mul_nonneg (ha k) (hp k).le) (Finset.mem_univ i)
  dsimp only at h
  rw [hi, one_mul] at h
  linarith

/-- A strict slack at just one winner annihilates every optimal certificate. -/
theorem inactive (u z : I → ℝ) (hu : ∀ i, 0 ≤ u i) (hz : ∀ i, 0 ≤ z i)
    (optimal : ∑ i, u i * z i = 0) (i : I) (pos : 0 < z i) : u i = 0 := by
  have h := Finset.single_le_sum (f := fun k => u k * z k)
    (fun k _ => mul_nonneg (hu k) (hz k)) (Finset.mem_univ i)
  rw [optimal] at h
  exact le_antisymm (le_of_not_gt fun hpos => (not_lt_of_ge h) (mul_pos hpos pos)) (hu i)

/-- The price readout ignores inactive terms and all unchanged slacks.
    Signed row weights are allowed. -/
theorem readout [DecidableEq I] (K : Finset I) (g : I → ℝ) (v : I → ℝ)
    (u : J → I → ℝ) (f score : J → ℝ)
    (load : ∀ i, g i = ∑ j, f j * u j i)
    (slackDiff : ∀ j, ∑ i, u j i * v i = -score j)
    (outside : ∀ i, i ∉ K → g i = 0 ∨ v i = 0) :
    ∑ i ∈ K, g i * v i = -∑ j, f j * score j := by
  calc
    _ = ∑ i, g i * v i := by
      refine Finset.sum_subset (Finset.subset_univ K) ?_
      intro i _ hi
      exact mul_eq_zero.mpr (outside i hi)
    _ = _ := by
      simp_rw [load, Finset.sum_mul, mul_assoc]
      rw [Finset.sum_comm]
      simp_rw [← Finset.mul_sum, slackDiff, mul_neg, Finset.sum_neg_distrib]

/-- If the simplex slot sees the vertex slack at the same optimizer
    on the other side, every nonnegative certificate pays it in full. -/
theorem simplexPrice {X : Type*} (u deficit : X → ℝ) (other : ℝ) (winner : X)
    (cert : ∀ x, u x + other = deficit x)
    (hu : 0 ≤ u winner) (ho : 0 ≤ other) (hz : deficit winner = 0) :
    ∀ x, u x = deficit x := by
  have h : other = 0 := by linarith [cert winner]
  intro x
  simpa [h] using cert x

#print axioms incidence
#print axioms expand
#print axioms reallocate
#print axioms strict
#print axioms inactive
#print axioms readout
#print axioms simplexPrice

end FailureRed
