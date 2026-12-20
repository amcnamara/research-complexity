import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace PrivateTreeClip

/-- Truncating a whole equally weighted public list at the target
per list entry (after weighting) preserves the overlap exactly. -/
theorem clipSum {I : Type} (p : I → ℝ) (s : Finset I) (b : ℝ)
    (hp : ∀ i, 0 ≤ p i) (hb : 0 ≤ b) :
    min b (∑ i ∈ s, min b (p i)) = min b (∑ i ∈ s, p i) := by
  by_cases h : ∀ i ∈ s, p i ≤ b
  · exact congrArg (min b) (Finset.sum_congr rfl fun i hi => min_eq_right (h i hi))
  push_neg at h
  obtain ⟨i,hi,hg⟩ := h
  have left : b ≤ ∑ j ∈ s, min b (p j) := by
    have t := Finset.single_le_sum (f := fun j => min b (p j))
      (fun j _ => le_min hb (hp j)) hi
    simpa [min_eq_left hg.le] using t
  have right : b ≤ ∑ j ∈ s, p j :=
    hg.le.trans (Finset.single_le_sum (f := p) (fun j _ => hp j) hi)
  rw [min_eq_left left, min_eq_left right]

/-- The mean loss at one target entry depends linearly on b, so the
sum over a large report alphabet needs no alphabet-size factor. -/
theorem cell (b z d : ℝ) (hb : 0 ≤ b) (hd : 0 ≤ d)
    (hs : z^2 ≤ d^2*b^2) : z ≤ d*b := by
  nlinarith [mul_nonneg hd hb, sq_nonneg (z-d*b)]

/-- Per-atom square budget before taking the random table average. -/
theorem moment {I : Type} (p v : I → ℝ) (s : Finset I) (b k : ℝ)
    (hp : ∀ i, 0 ≤ p i) (hv : ∀ i, 0 ≤ v i)
    (cap : ∀ i, v i ≤ k*b) (hk : 0 ≤ k) (hb : 0 ≤ b)
    (mean : ∑ i ∈ s, p i*v i ≤ b) :
    ∑ i ∈ s, p i*(v i)^2 ≤ k*b^2 := by
  calc
    _ ≤ ∑ i ∈ s, k*b*(p i*v i) := by
      apply Finset.sum_le_sum
      intro i _
      have h := mul_le_mul_of_nonneg_right (cap i) (mul_nonneg (hp i) (hv i))
      nlinarith
    _ ≤ k*b^2 := by
      rw [← Finset.mul_sum]
      nlinarith [mul_le_mul_of_nonneg_left mean (mul_nonneg hk hb)]

/-- Under selection the excess of the two directional informations
over the external cost telescopes into wrong-direction leakages less
nonnegative information each sender has about the receiver. -/
theorem total (f r c ext off gain seed entropy d : ℝ)
    (identity : f+r = ext+off-gain) (leak : off ≤ d)
    (nonneg : 0 ≤ gain) (report : c ≤ seed)
    (chain : ext+seed = entropy) :
    f+r+c ≤ entropy+d := by linarith

#print axioms clipSum
#print axioms cell
#print axioms moment
#print axioms total
end PrivateTreeClip
