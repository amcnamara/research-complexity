import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MixtureSeparate
open Finset

/-- A supporting line at the knot k of an absolute value with breakpoint j. -/
noncomputable def line (k j y : ℝ) : ℝ :=
  if k < j then j-y else if j < k then y-j else 0

theorem tangent (k j y : ℝ) :
    line k j y ≤ |y-j| ∧ line k j k = |k-j| := by
  unfold line
  split_ifs with h k'
  · rw [abs_of_neg (sub_neg.mpr h)]
    exact ⟨by linarith [neg_le_abs (y-j)], by ring⟩
  · rw [abs_of_pos (sub_pos.mpr k')]
    exact ⟨le_abs_self _, rfl⟩
  · have : k = j := by linarith
    simp [this]

theorem gap (K : Finset ℝ) (k y : ℝ) (hk : k ∈ K) :
    |y-k| ≤ ∑ j ∈ K, (|y-j| - line k j y) := by
  have hp (j : ℝ) (_ : j ∈ K) : 0 ≤ |y-j| - line k j y :=
    sub_nonneg.mpr (tangent k j y).1
  simpa [line] using single_le_sum hp hk

/-- Local copies of the same two nonnegative slope functions. -/
theorem slopes (p n a : ℝ) :
    max p 0 * (n+a) + max (-p) 0 * (n-a) = n*|p| + a*p := by
  rcases le_total 0 p with h | h
  · rw [max_eq_left h, max_eq_right (neg_nonpos.mpr h), abs_of_nonneg h]
    ring
  · rw [max_eq_right h, max_eq_left (neg_nonneg.mpr h), abs_of_nonpos h]
    ring

theorem reserve (M N t e d : ℝ) (hm : 1 ≤ M-N) (ht : e ≤ t)
    (hd : t ≤ |d|) : 0 ≤ (M-N)*|d|-e := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hm) (abs_nonneg d)]

/-- Pad at the common zero then divide by two. The upper bound on
the total variation uses a norm-one initial functional. -/
theorem pad (s : ℝ) (hs : |s| ≤ 1) :
    0 ≤ 2-s ∧ (s+(2-s))/2 = 1 ∧ (1+(2-s))/2 ≤ 2 := by
  obtain ⟨h1,h2⟩ := abs_le.mp hs
  constructor
  · linarith
  exact ⟨by ring, by linarith⟩

/-- Interpolate with the zero word to put the true reading below
the cut and the deliberately perturbed reading above it. -/
theorem between (p d e : ℝ) (hd : 0 < d) (he : 0 < e) (h : p ≤ -(d+e/2)) :
    ∃ t : ℝ, 0 < t ∧ t ≤ 1 ∧ t*p+d = -e/2 ∧ t*p+d+e = e/2 := by
  have hn : 0 < -p := by linarith
  refine ⟨(d+e/2)/(-p), div_pos (by linarith) hn,
    (div_le_one hn).mpr (by linarith), ?_⟩
  have hq := div_mul_cancel₀ (d+e/2) hn.ne'
  constructor <;> linarith

/-- Total variation two and bounded slopes guarantee simultaneous
nonnegative pairing with the two signed-part payments. -/
theorem large_constant {ι : Type} (I : Finset ι) (z a : ι → ℝ) (M : ℝ)
    (hm : 0 ≤ M) (hn : ∑ i ∈ I, |z i| ≤ 2) (hs : ∑ i ∈ I, z i = 1)
    (h : ∀ i ∈ I, |a i| ≤ M) :
    0 ≤ ∑ i ∈ I, (2*M+a i)*z i := by
  have hp (i) (hi : i ∈ I) : -(M*|z i|) ≤ a i*z i := by
    have h' := mul_le_mul_of_nonneg_right (h i hi) (abs_nonneg (z i))
    rw [← abs_mul] at h'
    exact (abs_le.mp h').1
  have hz := sum_le_sum hp
  rw [sum_neg_distrib, ← mul_sum] at hz
  simp_rw [add_mul, sum_add_distrib, ← mul_sum, hs, mul_one]
  linarith [mul_le_mul_of_nonneg_left hn hm]

#print axioms tangent
#print axioms gap
#print axioms slopes
#print axioms reserve
#print axioms pad
#print axioms between
#print axioms large_constant

end MixtureSeparate
