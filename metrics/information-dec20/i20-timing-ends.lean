import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith

namespace TimingEnds
open scoped RealInnerProductSpace

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-- Average squared Fourier response on a fixed marginal purification.
    The two endpoint outcomes act on the same purification. -/
theorem balanced (u v : E) (hu : ‖u‖ ≤ 1) (hv : ‖v‖ ≤ 1) :
    (‖u + v‖ ^ 2 + ‖u - v‖ ^ 2) / 8 ≤ (1:ℝ) / 2 := by
  have h := parallelogram_law_with_norm ℝ u v
  nlinarith [norm_nonneg u, norm_nonneg v]

/-- The vectors are direct sums over center flags, allowing arbitrary
    correlations between the flags and the joint two-end system. -/
theorem twoEnds (x y u v w z : E) (η score : ℝ)
    (hu : ‖u‖ ≤ 1) (hv : ‖v‖ ≤ 1) (hw : ‖w‖ ≤ 1) (hz : ‖z‖ ≤ 1)
    (left : ‖x‖ ^ 2 ≤ (‖u + v‖ ^ 2 + ‖u - v‖ ^ 2) / 8 + 2 * η)
    (right : ‖y‖ ^ 2 ≤ (‖w + z‖ ^ 2 + ‖w - z‖ ^ 2) / 8 + 2 * η)
    (project : score ≤ @inner ℝ E _ x y + 2 * η) :
    score ≤ 1 / 2 + 4 * η := by
  linarith [balanced u v hu hv, balanced w z hw hz, norm_sub_sq_real x y,
    sq_nonneg ‖x - y‖]

#print axioms balanced
#print axioms twoEnds
end TimingEnds
