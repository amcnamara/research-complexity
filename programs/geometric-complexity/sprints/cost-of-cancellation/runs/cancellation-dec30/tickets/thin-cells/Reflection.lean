import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Numerical lemmas for the real-row reflection count.
The minors, a Bézout certificate and the basis expansion are hypotheses. -/

namespace ThinCells
open Finset

/-- Three unit errors cannot hide a gap of six on a single affine branch. -/
theorem gap {p q r fp fq fr : ℝ} (sep : 2 * p + 6 ≤ q + r)
    (mid : fp ≤ p + 1) (left : q - 1 ≤ fq) (right : r - 1 ≤ fr) :
    2 * fp ≠ fq + fr := by
  linarith

/-- If all old minors are integer multiples of g and the replacement scales
them by a common real factor a, then a positive Bézout value for the new
minors is at least |a|g. This is the direction needed for contraction. -/
theorem scaledMinors {ι : Type*} (I : Finset ι) (v c : ι → ℤ)
    (w : ι → ℝ) {a g h : ℝ} (hg : 0 ≤ g) (hh : 0 < h)
    (scale : ∀ i ∈ I, w i = a * ((v i : ℝ) * g))
    (bezout : ∑ i ∈ I, (c i : ℝ) * w i = h) : |a| * g ≤ h := by
  let z : ℤ := ∑ i ∈ I, c i * v i
  have eq : h = (z : ℝ) * (a * g) := by
    rw [← bezout]
    simp only [z, Int.cast_sum, Int.cast_mul, Finset.sum_mul]
    apply sum_congr rfl
    intro i hi
    rw [scale i hi]
    ring
  have nz : z ≠ 0 := by
    intro hz
    rw [hz, Int.cast_zero, zero_mul] at eq
    exact hh.ne eq.symm
  have one : (1 : ℝ) ≤ |(z : ℝ)| := by
    rcases lt_or_gt_of_ne nz with hneg | hpos
    · have lo : (z : ℝ) ≤ -1 := by exact_mod_cast (show z ≤ -1 by omega)
      linarith [neg_le_abs (z : ℝ)]
    · have hi : (1 : ℝ) ≤ z := by exact_mod_cast (show 1 ≤ z by omega)
      exact hi.trans (le_abs_self _)
  have pos := mul_le_mul_of_nonneg_right one (abs_nonneg (a * g))
  rw [one_mul, ← abs_mul, ← eq, abs_of_pos hh, abs_mul, abs_of_nonneg hg] at pos
  exact pos

/-- A maximum-slack row expanded in a basis of the small-slack child
gives inequality (3) from the normalized replacement bounds. -/
theorem contraction {ι : Type*} (I : Finset ι) (a b : ι → ℝ)
    {V W M δ : ℝ} (hV : 0 ≤ V) (hW : 0 ≤ W) (hM : 0 < M)
    (expansion : ∑ i ∈ I, a i * b i = M)
    (slack : ∀ i ∈ I, 0 ≤ b i ∧ b i ≤ δ * M)
    (replacement : ∀ i ∈ I, |a i| * W ≤ V) :
    W ≤ (I.card : ℝ) * δ * V := by
  apply le_of_mul_le_mul_right _ hM
  calc
    W * M = ∑ i ∈ I, a i * W * b i := by
      rw [← expansion, Finset.mul_sum]
      apply sum_congr rfl
      intros
      ring
    _ ≤ ∑ _i ∈ I, V * (δ * M) := by
      apply sum_le_sum
      intro i hi
      have h := (mul_le_mul_of_nonneg_right (le_abs_self (a i)) hW).trans
        (replacement i hi)
      exact (mul_le_mul_of_nonneg_right h (slack i hi).1).trans
        (mul_le_mul_of_nonneg_left (slack i hi).2 hV)
    _ = (I.card : ℝ) * δ * V * M := by rw [sum_const, nsmul_eq_mul]; ring

/-- A bad flag tuple pays more than all possible positive contributions. -/
theorem invalidFlags {S T A : ℤ} (bad : 1 ≤ A)
    (cost : (S-1)^2 + (T-1)^2 ≤ A) : 32 * (S + T) < 128 * A := by
  have part (x : ℤ) : x ≤ 1 + (x-1)^2 := by
    by_cases hx : x ≤ 1
    · linarith [sq_nonneg (x-1)]
    · have hx' : 2 ≤ x := by omega
      nlinarith [mul_nonneg (show 0 ≤ x-1 by omega) (show 0 ≤ x-2 by omega)]
  linarith [part S, part T]


/-- Let l be the column optimizer minus the fixed binary word, evaluated
at z, z+a, z+b, z-a-b, and z+a+b. On the first four inputs this word
wins. Optimality of the column at z supplies the only lower estimate.
The final residual f is the envelope error at the last input. -/
theorem ternaryError {z za zb zab w f : ℝ}
    (hz : -1 ≤ z) (ha : za ≤ 1) (hb : zb ≤ 1) (hab : zab ≤ 1)
    (high : w = za + zb - z) (low : w = 2 * z - zab)
    (hf : |f| ≤ 1) : |f - w| ≤ 4 := by
  obtain ⟨fl, fu⟩ := abs_le.mp hf
  exact abs_le.mpr ⟨by linarith, by linarith⟩

/-- For j data bits in a live six-label group, count the best possible
three singled labels and the internal pairs. The last hypothesis says
that both endpoints are bounded by b after external charges. -/
theorem sixLabels (j a b : ℤ) (hj : 0 ≤ j) (hj' : j ≤ 6)
    (lo : 0 ≤ b) (hi : 18 - 6*a ≤ b) :
    j * (j-1) + 2 * min j 3 - 2*j*a ≤ 2*b := by
  have cases : j = 0 ∨ j = 1 ∨ j = 2 ∨ j = 3 ∨ j = 4 ∨ j = 5 ∨ j = 6 := by omega
  rcases cases with rfl | rfl | rfl | rfl | rfl | rfl | rfl <;> omega

#print axioms ternaryError
#print axioms sixLabels
#print axioms gap
#print axioms scaledMinors
#print axioms contraction
#print axioms invalidFlags

end ThinCells
