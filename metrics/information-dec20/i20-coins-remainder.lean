import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.Linarith

namespace PrivateRemainder

/-- Absorb a square-root Taylor loss into a strict slack term.
x represents sqrt(slack); y is the scaled error parameter. -/
theorem absorb {A B x y c : ℝ} (hc : 0 < c)
    (estimate : A + c*x^2 ≤ B + 2*x*y) :
    c*A ≤ c*B + y^2 := by
  nlinarith [mul_le_mul_of_nonneg_left estimate hc.le, sq_nonneg (c*x-y)]

/-- One sign uses the integrated dual. The other uses bare support.
gap is the combined-budget shortfall, p is the mean reveal excess. -/
theorem combine {d p j f t loss w gap : ℝ} (hw : 1 ≤ w)
    (chain : gap ≤ 1/3 + d*p - j - f + loss)
    (deficit : -loss ≤ f) (tdef : t = 1/3-j-2*p)
    (dual : w*t ≤ f+loss) :
    gap ≤ (2+d)*p+2*loss := by
  rcases le_total t 0 with ht|ht
  · linarith
  · nlinarith [mul_nonneg (sub_nonneg.mpr hw) ht]

/-- Retaining only masks strictly past the predicted threshold
cannot give a large slice when the deterministic error bound holds. -/
theorem slice {n d k pivot gap loss : ℝ} (hd : 0 < d+2)
    (combined : gap = -(2+d)*pivot)
    (high : n ≤ -k) (eps : gap ≤ (2+d)*n+loss) :
    (2+d)*(k-pivot) ≤ loss := by
  nlinarith [mul_le_mul_of_nonneg_left high hd.le]

/-- Each index is an input-message pair. w is its original probability.
a is valid decoder probability on a slice, and b includes the target
shell probability and the uniform input probability. h is retained mass. -/
theorem shells {ι : Type*} (s : Finset ι) (h w a b : ι → ℝ)
    (hw : ∀ i, 0 ≤ w i) (ha : ∀ i, 0 ≤ a i) (hb : ∀ i, 0 ≤ b i)
    (hh : ∀ i ∈ s, 0 ≤ h i)
    (full : ∀ i ∈ s, h i ≤ w i * a i)
    (pair : ∀ i ∈ s, h i ≤ b i) :
    ∑ i ∈ s, h i ≤ Real.sqrt (∑ i ∈ s, w i * b i) *
                      Real.sqrt (∑ i ∈ s, a i) := by
  refine le_trans (Finset.sum_le_sum ?_)
    (Real.sum_sqrt_mul_sqrt_le (f := fun i ↦ w i * b i) s
      (fun i ↦ mul_nonneg (hw i) (hb i)) ha)
  intro i hi
  rw [← Real.sqrt_mul (mul_nonneg (hw i) (hb i))]
  apply Real.le_sqrt_of_sq_le
  rw [sq, mul_right_comm (w i)]
  exact mul_le_mul (full i hi) (pair i hi) (hh i hi) (mul_nonneg (hw i) (ha i))

#print axioms shells
#print axioms absorb
#print axioms combine
#print axioms slice
end PrivateRemainder
