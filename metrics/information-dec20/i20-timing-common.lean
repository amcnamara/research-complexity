import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace SelectiveFeedback

/-- The long payload has expected length 2000 on requests.
A mark with false-positive rate p is used for the short inputs.
Each answer also includes two mask bits at every site. -/
noncomputable def meanBits (a g p : ℝ) : ℝ := 2 + (1000*a + 2000*(1-a) + 1000*p*g)/2

theorem margins (a g : ℝ) (ha : 0 ≤ a) (hg : g ≤ 1) :
    meanBits a g (1/4) ≤ 1127 ∧
    (g ≤ 1/2 + 2*a → meanBits a g (1/2) ≤ 1127) := by
  unfold meanBits
  constructor
  · linarith
  · intro h
    linarith

/-- Cost of the refinement as a function of the conditional input fractions. -/
def price (c u v a g : ℝ) : ℝ := c + u*a + v*g

theorem triangle (a g c u v d : ℝ) (ha : 0 ≤ a) (hg : g ≤ 1)
    (region : 1/2 + 2*a ≤ g)
    (p : price c u v 0 (1/2) ≤ d)
    (q : price c u v 0 1 ≤ d)
    (s : price c u v (1/4) 1 ≤ d) :
    price c u v a g ≤ d := by
  have p' := mul_le_mul_of_nonneg_left p (show 0 ≤ 2*(1-g) by linarith)
  have q' := mul_le_mul_of_nonneg_left q (show 0 ≤ 2*g-1-4*a by linarith)
  have s' := mul_le_mul_of_nonneg_left s (show 0 ≤ 4*a by linarith)
  unfold price at *
  linarith

/-- A single first kernel covering both priors cannot use a high
false-positive probability on short inputs. -/
theorem falsePositive (d f : ℝ)
    (payload : (999/2000)*(199999/100 + 1000*d - 2/1000) ≤ f) (bound : f ≤ 1130) :
    d < 263/1000 := by
  linarith

#print axioms margins
#print axioms triangle
#print axioms falsePositive
end SelectiveFeedback
