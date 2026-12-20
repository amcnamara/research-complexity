import Mathlib.MeasureTheory.Measure.Haar.NormedSpace

namespace LinearSupport
open Finset

/-- At each difference, paying to reveal a shared class costs at most the
mutual information. The two child divergences use unchanged proposals. -/
theorem child (dl dr info shared : ℝ) (hl : 0 ≤ dl) (hr : 0 ≤ dr)
    (hi : shared ≤ info) :
    shared ≤ dl + dr + info ∧
    (dl + shared) + (dr + shared) ≤ 2 * (dl + dr + info) := by
  constructor <;> linarith

/-- Finite log-sum bound when the masks have positive weights w.
The probability of each index is strictly positive on the retained list. -/
theorem logSum {ι : Type} [Fintype ι] (p w : ι → ℝ) (Z : ℝ)
    (hp : ∀ i, 0 < p i) (hw : ∀ i, 0 < w i) (hz : 0 < Z)
    (hm : ∑ i, p i = 1) (hs : ∑ i, w i ≤ Z) :
    ∑ i, p i * (Real.log (w i) - Real.log (p i)) ≤ Real.log Z := by
  have hi : ∀ i, p i * (Real.log (w i) - Real.log (p i)) ≤
      w i / Z - p i + p i * Real.log Z := by
    intro i
    have h := Real.log_le_sub_one_of_pos (div_pos (hw i) (mul_pos (hp i) hz))
    rw [Real.log_div (hw i).ne' (mul_pos (hp i) hz).ne',
      Real.log_mul (hp i).ne' hz.ne'] at h
    have he : p i * (w i / (p i * Z)) = w i / Z := by
      have := (hp i).ne'
      field_simp
      ring
    nlinarith [mul_le_mul_of_nonneg_left h (hp i).le]
  apply (sum_le_sum (fun i _ => hi i)).trans
  rw [sum_add_distrib, sum_sub_distrib, ← sum_div, ← sum_mul, hm, one_mul]
  linarith [(div_le_one hz).mpr hs]

/-- H is the legal entropy, d its divergence. v is the next log bound.
h is the mask entropy, c the mean shared entropy, w the mean child log
bound, and e the mean sum of the two conditional child divergences. -/
theorem entropyStep (H d v h c w e a : ℝ) (ha : 0 ≤ a)
    (hs : 2*H ≤ h + c + w + a*e) (hc : c ≤ 2*d)
    (he : e ≤ 4*d) (hw : h + w ≤ 2*v) :
    H ≤ v + (2*a+1)*d := by
  nlinarith [mul_le_mul_of_nonneg_left he ha]

/-- Pass the bound through a posterior label with overlap loss l. -/
theorem overlap (target labels v H d l a : ℝ) (ha : 0 ≤ a)
    (hmin : target - l ≤ labels + H) (hd : d ≤ l)
    (hc : H ≤ v + a*d) : target ≤ labels + v + (a+1)*l := by
  nlinarith [mul_le_mul_of_nonneg_left hd ha]

theorem close (F U β : ℝ) (hu : β ≤ U) (hf : 0 < F)
    (h : F^2 ≤ U^2 + β*(F-U)) : F ≤ U := by
  by_contra! h'
  nlinarith [mul_pos (sub_pos.mpr h') (show 0 < F + U - β by linarith)]

/-- Direct sums of candidate values solve the same recursion. -/
theorem tensor {ι κ : Type} [Fintype ι] [Fintype κ]
    (p q : ι → ℝ) (r s : κ → ℝ) (U V : ℝ)
    (hu : ∑ i, p i*q i = U^2) (hv : ∑ j, r j*s j = V^2) :
    ∑ i, ∑ j, (p i*r j)*(q i*s j) = (U*V)^2 := by
  rw [mul_pow, ← hu, ← hv, sum_mul]
  apply sum_congr rfl
  intro i _
  rw [mul_sum]
  exact sum_congr rfl fun j _ => by ring

/-- Separating equal and opposite signed columns by real addition and
subtraction. The boundary column, if present, is in the first sum. -/
theorem balanced (a b : ℝ) : (a+b = 0 ∧ a-b = 0) ↔ (a = 0 ∧ b = 0) := by
  constructor
  · rintro ⟨hp, hm⟩
    constructor <;> linarith
  · rintro ⟨rfl, rfl⟩
    norm_num

/-- For the complete graph on four vertices, two-copy counting
with r row pairs, c column pairs and t rectangles. -/
theorem twoCopies (r c t : ℕ) (hr : r ≤ 24) (hc : c ≤ 24)
    (ht : 2*t ≤ 3*r) (hp : 136 ≤ r+c+49+t) : False := by omega

#print axioms child
#print axioms logSum
#print axioms entropyStep
#print axioms overlap
#print axioms close
#print axioms tensor
#print axioms balanced
#print axioms twoCopies
end LinearSupport
