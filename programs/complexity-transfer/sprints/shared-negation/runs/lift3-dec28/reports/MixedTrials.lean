import Mathlib.Tactic

namespace LiftThree.MixedTrials

/-- Scores have two positive counts and a fixed offset. Negative
    coefficients can be handled by exchanging the two banks. -/
theorem digit (a b : ℕ) (c : ℤ) (u : ℕ) :
    (u : ℤ) * ((a : ℤ) - b + c) =
      ↑(u*a) - ↑(u*b) + u*c := by
  push_cast
  ring

/-- A common split applies to every positive and negative after shifting. -/
theorem recover (a b q d r : ℤ) (lo : r*d ≤ b) (hi : b < (r+1)*d)
    (x : Bool) (pos : x = true → q+d ≤ a-b) (neg : x = false → a-b ≤ q) :
    (q+(r+1)*d ≤ a ↔ x = true) := by
  cases x with
  | true => simp only [iff_true]; linarith [pos rfl]
  | false => simp; linarith [neg rfl]

/-- The charge h can exceed b when disagreements are paid against the margin. -/
theorem variance (m b h d : ℝ) (hb : 0 ≤ b) (control : d^2 ≤ 1) :
    h * d^2 ≤ b + m*d - (m*d - (h-b)*d^2) := by
  nlinarith [mul_le_mul_of_nonneg_left control hb]

/-- Cancel the proposal probabilities and bound the second moment
    without replacing every trial by the most expensive one. -/
theorem moment {ι : Type} [Fintype ι] (m : ℝ) (a p b h d : ι → ℝ)
    (pa : ∀ i, 0 ≤ a i) (pb : ∀ i, 0 < b i)
    (small : ∀ i, d i ^ 2 ≤ 1)
    (change : ∀ i, p i * h i = a i / b i)
    (good : (∑ i, a i) ≤ ∑ i, a i / b i * (m*d i - (h i-b i)*d i^2)) :
    (∑ i, p i * (h i * d i)^2) ≤ m * ∑ i, p i * (h i * d i) := by
  have step (i : ι) :
      p i * (h i*d i)^2 ≤
        a i + m * (p i * (h i*d i)) - a i/b i * (m*d i - (h i-b i)*d i^2) := by
    have ok := mul_le_mul_of_nonneg_left
      (variance m (b i) (h i) (d i) (pb i).le (small i))
      (div_nonneg (pa i) (pb i).le)
    have eq : a i/b i * b i = a i := div_mul_cancel₀ _ (pb i).ne'
    have one := congrArg (fun z => z * h i * d i ^ 2) (change i)
    have two := congrArg (fun z => m * z * d i) (change i)
    dsimp at one two
    linarith only [ok, eq, one, two]
  have all := Finset.sum_le_sum (s := Finset.univ) (fun i _ => step i)
  rw [Finset.sum_sub_distrib, Finset.sum_add_distrib, ← Finset.mul_sum] at all
  linarith

/-- The old relative test suffices for the new payoff with a third
    of the scale assigned to second moments. -/
theorem relative (m b h p q v : ℝ) (mpos : 0 ≤ m)
    (lim : 3*(h-b) ≤ m) (vpos : 0 ≤ v) (joint : v ≤ p+q)
    (old : 3*b ≤ 2*m*(p-2*q)) :
    b ≤ m*(p-q) - (h-b)*v := by
  nlinarith [mul_le_mul_of_nonneg_left joint mpos, mul_le_mul_of_nonneg_right lim vpos]

#print axioms digit
#print axioms recover
#print axioms variance
#print axioms moment
#print axioms relative

end LiftThree.MixedTrials
