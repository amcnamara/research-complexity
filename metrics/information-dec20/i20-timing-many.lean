import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Abel

namespace TimingMany
variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-- A single balanced filler term. The vectors are the two tagged
    Fourier coefficients on each side, with Alice absorbed on one side. -/
theorem filler (a b c d : E) :
    (@inner ℝ E _ a (c+d) + @inner ℝ E _ b (c-d)) / 2 ≤
      (3/8 : ℝ) * (‖a‖^2 + ‖b‖^2 + ‖c‖^2 + ‖d‖^2) := by
  have aux (x y : E) : @inner ℝ E _ x y ≤
      (3/4 : ℝ) * ‖x‖^2 + (1/3 : ℝ) * ‖y‖^2 := by
    nlinarith [real_inner_le_norm x y, sq_nonneg (3*‖x‖-2*‖y‖)]
  have h := parallelogram_law_with_norm ℝ c d
  nlinarith [aux a (c+d), aux b (c-d), sq_nonneg ‖c‖, sq_nonneg ‖d‖]

/-- Deleting one partial setting would make three local swaps
    negate a word while both orderings nearly fix the same signed state. -/
theorem three_swaps (w s t u v : E) (unit : ‖w‖ = 1)
    (first : ‖w-s‖ ≤ 3/16) (last : ‖w-v‖ ≤ 3/16)
    (h₁ : ‖s+t‖ ≤ 1/2) (h₂ : ‖t+u‖ ≤ 1/2) (h₃ : ‖u+v‖ ≤ 1/2) :
    False := by
  have h : (w-s)+(s+t)+(-(t+u))+(u+v)+(w-v) = w+w := by abel
  have bound := norm_add_le ((w-s)+(s+t)+(-(t+u))+(u+v)) (w-v)
  rw [h, ← two_smul ℝ w, norm_smul, unit, Real.norm_of_nonneg (by norm_num : (0:ℝ) ≤ 2)] at bound
  linarith [norm_add_le (w-s) (s+t), norm_add_le ((w-s)+(s+t)) (-(t+u)),
    norm_add_le ((w-s)+(s+t)+(-(t+u))) (u+v), norm_neg (t+u)]

#print axioms filler
#print axioms three_swaps
end TimingMany
