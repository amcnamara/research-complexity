import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace BlockDirections

-- A quadratic vanishing on all singleton and doubleton supports
-- has each pair coefficient equal to its value at the empty word.
theorem pairCoeff (c a b d : ℝ)
    (one : c + a = 0) (two : c + b = 0) (both : c + a + b + d = 0) :
    d = c := by linarith

-- Z=0 leaves only V and Z-V tight. Testing the V and Z
-- directions of any normalized visible combination fixes both weights.
theorem lowerWeights (x y : ℝ) (vertical : x - y = 0) (visible : y = 1) :
    x = 1 ∧ y = 1 := by constructor <;> linarith

-- Z=1 leaves 1-rho-V and rho+V-Z tight.
theorem upperWeights (x y : ℝ) (vertical : -x + y = 0) (visible : -y = -1) :
    x = 1 ∧ y = 1 := by constructor <;> linarith

-- Even a single test column must increase rho.
theorem split (dr dv : ℝ) (inc : 0 < dr) (left : 0 ≤ dv)
    (right : 0 ≤ -dr - dv) : False := by linarith

-- Combining the two slack readings recovers an ordinary box row.
theorem regroup (r v z : ℝ) :
    v + (z-v) = z ∧ (1-r-v) + (r+v-z) = 1-z := by
  constructor <;> linarith

-- Total coefficient mass over the two alternative sets.
theorem capacity (a b f g x y : ℝ) (h : f + g = 1)
    (ha : a ≤ f) (hb : b ≤ g) (hx : x ≤ a) (hy : y ≤ b) :
    x + y ≤ 1 := by linarith

#print axioms pairCoeff
#print axioms lowerWeights
#print axioms upperWeights
#print axioms split
#print axioms regroup
#print axioms capacity
end BlockDirections
