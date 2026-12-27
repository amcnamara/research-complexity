import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.Ring

namespace Preview

def groupAt (k t : ℕ) := min t (k-t)
def forward (k t : ℕ) := if t+1 = k then 0 else t+1
def reverseSign (k t : ℕ) := if t = 0 then 0 else k-t

theorem sameGroup {k t : ℕ} (ht : t < k) :
    groupAt k (reverseSign k t) = groupAt k t := by
  unfold groupAt reverseSign
  split <;> omega

theorem neighbors {k t : ℕ} (ht : t < k) :
    groupAt k (forward k t) ≤ groupAt k t + 1 ∧
    groupAt k t ≤ groupAt k (forward k t) + 1 := by
  unfold groupAt forward
  split <;> omega

/-- Both nonidentity destinations in the coordinates (difference, row).
    A row counter moving backwards in the V field and forwards in
    the H field suffices on every residue. -/
theorem destinations {k : ℕ} (a c j : ZMod k) :
    let t := a+c+j
    ((a+2*c+j)-c, a+2*c+j) = (t, 2*t-j-a) ∧
    (a-(c+2*a+j), a) = (-t, a) := by
  dsimp
  constructor <;> apply Prod.ext <;> dsimp <;> ring

#print axioms sameGroup
#print axioms neighbors
#print axioms destinations
end Preview
