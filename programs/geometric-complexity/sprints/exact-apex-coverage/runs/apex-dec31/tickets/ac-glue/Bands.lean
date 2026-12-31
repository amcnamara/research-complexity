import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ApexGlue

/-- t is the amount removed at the isolated rank, y the previous sorted
    gap and r the terminal gap. Each pair has total M*(r-K*y). -/
theorem terminalPair {r y t K M g p : ℝ}
    (hy : 0 ≤ y) (hk : 0 ≤ K) (hg : 1 ≤ g) (hm : 2*g ≤ M)
    (ht : 0 < t) (sep : t ≤ r - ((M+1)*K + 2*g)*y)
    (lower : (2*g-1)*r ≤ p) (upper : p ≤ (2*g-1)*r + K*y) :
    (2*g-1)*t ≤ min p (M*(r-K*y)) ∧
    (M-2*g+1)*t ≤ M*(r-K*y) - min p (M*(r-K*y)) := by
  have om : 0 ≤ M := by linarith
  have k : 0 ≤ K*y := mul_nonneg hk hy
  have sy : 0 ≤ 2*g*y := mul_nonneg (by linarith) hy
  have small : t ≤ r-K*y := by linarith [mul_nonneg om k]
  have byOne : (M+1)*K*y ≤ r-t := by linarith
  constructor
  · refine le_min ?_ ?_
    · exact (mul_le_mul_of_nonneg_left (show t ≤ r by linarith)
        (show 0 ≤ 2*g-1 by linarith)).trans lower
    · exact (mul_le_mul_of_nonneg_right (show 2*g-1 ≤ M by linarith) ht.le).trans
        (mul_le_mul_of_nonneg_left small om)
  · have pay := mul_le_mul_of_nonneg_right (show 1 ≤ M-2*g+1 by linarith)
      (show 0 ≤ r-t by linarith)
    linarith [min_le_left p (M*(r-K*y))]

theorem lowerPair {r y t K M g p : ℝ}
    (hy : 0 ≤ y) (hk : 0 ≤ K) (hg : 1 ≤ g) (hm : 2*g ≤ M)
    (sep : t ≤ r - ((M+1)*K + 2*g)*y) (upper : p ≤ 2*g*y) :
    M*t ≤ M*(r-K*y) - min p (M*(r-K*y)) := by
  have om : 0 ≤ M := by linarith
  have paid : 2*g*y ≤ r-K*y-t := by
    linarith [mul_nonneg om (mul_nonneg hk hy)]
  have hy' : 0 ≤ 2*g*y := mul_nonneg (by linarith) hy
  have pay := mul_le_mul_of_nonneg_right (show 1 ≤ M by linarith)
      (show 0 ≤ r-K*y-t by linarith)
  linarith [min_le_left p (M*(r-K*y))]

theorem upperPair {r y t K M g p u : ℝ}
    (hy : 0 ≤ y) (hk : 0 ≤ K) (hg : 1 ≤ g) (hm : 2*g ≤ M)
    (ht : 0 < t) (sep : t ≤ r - ((M+1)*K + 2*g)*y)
    (large : M*r < u) (lower : g*u ≤ p) :
    M*t ≤ min p (M*(r-K*y)) := by
  have om : 0 ≤ M := by linarith
  have k : 0 ≤ K*y := mul_nonneg hk hy
  have sy : 0 ≤ 2*g*y := mul_nonneg (by linarith) hy
  have small : t ≤ r-K*y := by linarith [mul_nonneg om k]
  have mr := mul_le_mul_of_nonneg_left (show t ≤ r by linarith) om
  have hu : 0 ≤ u := by linarith [mul_nonneg om ht.le]
  exact le_min (by linarith [mul_le_mul_of_nonneg_right hg hu])
    (mul_le_mul_of_nonneg_left small om)

/-- A positive isolated band determines the same side of each other gap. -/
theorem share {r u t : ℝ} (ht : 0 < t) (sm : t ≤ r)
    (side : u < r ∨ 2*r < u) :
    min t (max 0 (u-r)) = if u < r then 0 else t := by
  rcases side with low|high
  · rw [if_pos low, max_eq_left (by linarith : u-r ≤ 0), min_eq_right ht.le]
  · rw [if_neg (by linarith : ¬u < r), max_eq_right (by linarith : 0 ≤ u-r),
      min_eq_left (by linarith : t ≤ u-r)]

theorem signedGap {z t : ℝ} (ht : 0 ≤ t) (small : t ≤ |z|) :
    |max (-t) (min t z)| = t := by
  rcases le_total 0 z with pos|neg
  · rw [abs_of_nonneg pos] at small
    rw [min_eq_left small, max_eq_right (by linarith : -t ≤ t), abs_of_nonneg ht]
  · rw [abs_of_nonpos neg] at small
    rw [min_eq_right (by linarith : z ≤ t), max_eq_left (by linarith : z ≤ -t),
      abs_neg, abs_of_nonneg ht]

/-- Restricting old coefficients to the refined chamber. -/
theorem moveWeights {ι : Type} (s : Finset ι) (w f c : ι → ℝ) (t : ℝ) :
    (∑ i ∈ s, w i * (f i - c i*t)) + (∑ i ∈ s, w i*c i)*t =
      ∑ i ∈ s, w i*f i := by
  rw [Finset.sum_mul, ← Finset.sum_add_distrib]
  exact Finset.sum_congr rfl fun i _ => by ring

/-- For the new label, support is the union over the fixed positive
    coefficient multipliers, on both sides of a strict link. -/
theorem unionWeights {ι : Type} (s : Finset ι) (w c : ι → ℝ)
    (nw : ∀ i ∈ s, 0 ≤ w i) (nc : ∀ i ∈ s, 0 ≤ c i) :
    0 < (∑ i ∈ s, w i*c i) ↔ ∃ i ∈ s, 0 < w i ∧ 0 < c i := by
  constructor
  · intro h
    by_contra miss
    have zero : (∑ i ∈ s, w i*c i) = 0 := by
      apply Finset.sum_eq_zero
      intro i hi
      rcases (nw i hi).eq_or_lt with eq|pos
      · simp [← eq]
      rcases (nc i hi).eq_or_lt with eq|pos'
      · simp [← eq]
      exact (miss ⟨i,hi,pos,pos'⟩).elim
    exact (ne_of_gt h) zero
  · rintro ⟨i,hi,pos,pos'⟩
    exact lt_of_lt_of_le (mul_pos pos pos')
      (Finset.single_le_sum (f := fun j => w j*c j)
        (fun j hj => mul_nonneg (nw j hj) (nc j hj)) hi)

#print axioms terminalPair
#print axioms lowerPair
#print axioms upperPair
#print axioms share
#print axioms signedGap
#print axioms moveWeights
#print axioms unionWeights
end ApexGlue
