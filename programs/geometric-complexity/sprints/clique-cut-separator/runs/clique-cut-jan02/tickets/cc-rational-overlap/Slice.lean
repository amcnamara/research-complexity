import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace OverlapSlice

noncomputable def g (x : ℝ) := (x-1)*(x-2)/2

/-- The exact hit expansion for either binary control. -/
theorem expand (u v j : ℝ) (hu : u*u = u) (hv : v*v = v) :
    g (u+v+j) = (1-u-v+u*v) + (u+v-1)*j + j*(j-1)/2 := by
  unfold g
  nlinarith

/-- The face functional on the scaled signed section vanishes identically. -/
theorem face (q M : ℝ) :
    q^2*M + (2*q-1)*(-q*M) + q*(q-1)*M = 0 := by ring

/-- The control and data linear terms fix the direct word loss exactly. -/
theorem word (s t mass singles pairs : ℝ) :
    (1-s-(1-t)+s*(1-t))*mass + (s+(1-t)-1)*singles + pairs =
    t*(1-s)*mass + (s-t)*singles + pairs := by ring

/-- The one-control pair test also works on negative entries. -/
theorem negative (E u p mass singles : ℝ) (hE : 0 < E) (hp : p < 0) :
    g 1 * mass + (u + (1-u)-1)*singles + E*p < 0 := by
  have h : g 1 = 0 := by unfold g; norm_num
  rw [h, zero_mul, zero_add]
  have hz : u + (1-u)-1 = 0 := by ring
  rw [hz, zero_mul, zero_add]
  exact mul_neg_of_pos_of_neg hE hp

#print axioms expand
#print axioms face
#print axioms word
#print axioms negative
end OverlapSlice
