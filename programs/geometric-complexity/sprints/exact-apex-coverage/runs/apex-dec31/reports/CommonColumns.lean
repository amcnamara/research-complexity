import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

namespace CommonColumns
open Finset

/-- The coefficient identity after the median split. U,V are the
    total positive and negative deviations, X,Y their selected sums. -/
theorem expansion (b₀ t m U V X Y j : ℝ) :
    let r := -b₀ - (t-1)*m - U
    let s := b₀ + (t+1)*m - V
    2*(j * (b₀ + (t+j)*m + X - Y)) =
      r*j*(j-1) + s*j*(j+1) +
      U*j*(j-1) + 2*X*j + V*j*(j+1) - 2*Y*j := by
  dsimp
  ring

/-- Reconstruct from arbitrary weights, including after clipping. -/
theorem rebuild (t r s U V X Y j : ℝ) :
    let m := (r+s+U+V)/2
    let b := s-(t+1)*m+V
    2*(j * (b + (t+j)*m + X - Y)) =
      r*j*(j-1) + s*j*(j+1) +
      U*j*(j-1) + 2*X*j + V*j*(j+1) - 2*Y*j := by
  dsimp
  ring

theorem neighbors (b t m U V : ℝ) :
    (-1 : ℝ)*(b+(t-1)*m+U) = -b-(t-1)*m-U ∧
    (1 : ℝ)*(b+(t+1)*m-V) = b+(t+1)*m-V := by
  constructor <;> ring

/-- Strictly positive consecutive products of integers are at least two. -/
theorem consecutive (j : ℤ) : j*(j-1) = 0 ∨ 2 ≤ j*(j-1) := by
  rcases le_or_gt j (-1) with h|h
  · right
    nlinarith
  have lo : 0 ≤ j := by omega
  rcases eq_or_lt_of_le lo with he|hp
  · left
    rw [← he]
    ring
  rcases eq_or_lt_of_le (show 1 ≤ j by omega) with he|ha
  · left
    rw [← he]
    ring
  right
  nlinarith [show 2 ≤ j by omega]

/-- The part lying below zero is unchanged by the upper cap. -/
theorem clipGain (p R : ℝ) (hr : 0 ≤ R) : 0 ≤ min p (2*R) - min p 0 := by
  exact sub_nonneg.mpr (min_le_min_left _ (by linarith))

theorem paidRay (p R a : ℝ) (hr : 0 ≤ R) (hp : 2*R < p) (ha : 1 ≤ a) :
    2*R ≤ (min p (2*R) - min p 0)*a := by
  rw [min_eq_right hp.le, min_eq_right (show 0 ≤ p by linarith)]
  nlinarith

/-- If any clipped coefficient can affect this label, its remaining
    contribution pays twice the entire possible negative error. -/
theorem protectedGap {I : Type*} (s : Finset I) (p a : I → ℝ) (R b : ℝ)
    (hr : 0 ≤ R) (ha : ∀ i ∈ s, 0 ≤ a i)
    (loss : -R ≤ b + ∑ i ∈ s, min (p i) 0 * a i)
    (hit : ∃ i ∈ s, 2*R < p i ∧ 1 ≤ a i) :
    R ≤ b + ∑ i ∈ s, min (p i) (2*R) * a i := by
  obtain ⟨i,hi,hp,ha'⟩ := hit
  have h : 2*R ≤ ∑ j ∈ s, (min (p j) (2*R) - min (p j) 0)*a j := by
    exact (paidRay (p i) R (a i) hr hp ha').trans
      (single_le_sum (f := fun j => (min (p j) (2*R) - min (p j) 0)*a j)
      (fun j hj => mul_nonneg (clipGain (p j) R hr) (ha j hj)) hi)
  simp only [sub_mul, sum_sub_distrib] at h
  linarith

theorem noHit {I : Type*} (s : Finset I) (p a : I → ℝ) (R : ℝ)
    (miss : ∀ i ∈ s, 2*R < p i → a i = 0) :
    ∑ i ∈ s, min (p i) (2*R)*a i = ∑ i ∈ s, p i*a i := by
  apply sum_congr rfl
  intro i hi
  rcases le_or_gt (p i) (2*R) with h|h
  · rw [min_eq_left h]
  · rw [miss i hi h, mul_zero, mul_zero]

theorem emptyResidual (p : ℝ) (hp : 0 ≤ p) : min p (2*(0:ℝ)) = 0 := by
  simp [min_eq_right hp]

/-- On a balanced sign patch the designated pattern beats all other
    labels even after arbitrary perturbations of the indicated cost. -/
theorem signGuard {gap change D error : ℝ} (h : D ≤ gap)
    (hc : -error ≤ change) (hd : error < D) : 0 < gap + change := by
  linarith

/-- The active interval has a varying right shift, also when two
    copies of the same tag contributions are present. -/
theorem band {x δ y : ℝ} (h : 0 ≤ δ) (hu : δ ≤ 1/16)
    (hx : 3/4 ≤ x) (hy : y ≤ 1/2) :
    3/4 + 6/256 < 1-δ ∧ 1-δ + 6/256 < 5/4 ∧
    y*(1-δ) + 6/256 < x := by
  have hh : 0 ≤ (1/2-y)*(1-δ) := mul_nonneg (by linarith) (by linarith)
  refine ⟨?_, ?_, ?_⟩ <;> linarith

theorem secondDifference {a b c h δ : ℝ}
    (lo : 1 - δ - 3/256 ≤ a) (mid : b ≤ 1 + 3/256)
    (hi : 5/4 - 3/256 ≤ c) (hd : δ ≤ 1/16)
    (gap : h = a - 2*b + c) : 1/8 < h := by
  linarith

/-- In joint row space, an earlier row has positive gap at the final
    new label. Hence a span of codimension one containing it cannot
    be the hyperplane of that label. -/
theorem different {V : Type*} (f : V → ℝ) (p q : V → Prop)
    (hq : ∀ v, q v → f v = 0) (v : V) (hv : p v) (hp : 0 < f v) :
    p ≠ q := by
  intro h
  rw [h] at hv
  exact ne_of_gt hp (hq v hv)

#print axioms expansion
#print axioms rebuild
#print axioms neighbors
#print axioms consecutive
#print axioms clipGain
#print axioms paidRay
#print axioms protectedGap
#print axioms noHit
#print axioms emptyResidual
#print axioms signGuard
#print axioms band
#print axioms secondDifference
#print axioms different
end CommonColumns
