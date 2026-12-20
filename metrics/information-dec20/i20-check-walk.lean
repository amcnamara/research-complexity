import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace WalkReview

/-- Coordinates are squared norms x,z,h and c = Re ⟨v,w⟩ from the two equal lists. -/
noncomputable def metric (x z h c : ℝ) := x+z+17/116*(h-c)

/-- Sum the two probes, resets, completion and both signs of the split.
The scalar e includes the cross term with the terminal list, arbitrary here. -/
noncomputable def terminal (x z h c e : ℝ) :=
  ((x+z+2*c)+(x+z-2*c) + 2*(x+z)
    + (156*x+352*z)/16 + (478*x+180*z)/16
    + 2*(17/8)*((x/4+z-c + h/4-e) + (x/4+z-c + h/4+e + 3*h/2))) / 64

theorem continuation (x z h c e : ℝ) :
    terminal x z h c e +
      2*(metric x z h c + metric (8*x) (z/8) h c + metric (x/8) (8*z) h c)/64 =
    metric x z h c := by
  unfold terminal metric
  ring

theorem lower (x z h c : ℝ) (bound : 0 ≤ x+z-2*c) :
    215/232*(x+z) + 17/116*h ≤ metric x z h c := by
  unfold metric
  linarith only [bound]

theorem encoded (x z : ℝ) : metric x z 1 1 = x + z := by
  unfold metric
  ring

#print axioms WalkReview.continuation
#print axioms WalkReview.lower
#print axioms WalkReview.encoded
end WalkReview
