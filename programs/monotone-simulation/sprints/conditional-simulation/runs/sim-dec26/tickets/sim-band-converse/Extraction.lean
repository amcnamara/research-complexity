import Std

namespace Extraction

def clipped (r c : Nat) (lo hi : Bool) :=
  if lo then (if hi then c else max c r)
  else (if hi then min c r else r)

/-- lo = A or V, hi = D or not B. Even arbitrary answers after
    permutations cannot reverse the strict rank order here. -/
theorem sorted (i j c e y z : Nat) (hi lo : Bool) (lt : i < j)
    (bit : y ≤ 1) :
    2 * clipped i c false hi + y < 2 * clipped j e lo false + z := by
  cases hi <;> cases lo <;> simp [clipped] <;> omega

/-- There is room to keep the four selected disjoint deletions. -/
theorem deleteBudget (b w h i j : Nat)
    (balance : w ≤ b)
    (limit : h+4 ≤ w) (lt : i < j) (endpt : j ≤ h) :
    4 ≤ 2*w-(j-i) ∧ 2*w-(j-i) ≤ b+w ∧
    i + 2*w = j + (2*w-(j-i)) := by omega

theorem average (u omitted residual possible : Nat)
    (size : 32*u ≤ omitted) (lost : omitted ≤ residual+10*u)
    (expectation : residual ≤ 8*possible) :
    2*u ≤ possible := by omega

/-- k disjoint missing pairs prohibit more than n-k vertices. -/
theorem noClique (b w insideA insideB : Nat) (balance : w ≤ b)
    (noBoth : insideB = 0 ∨ insideA ≤ 2)
    (one : insideA + 1 ≤ b) (three : insideB + 3 ≤ w) :
    insideA + insideB < b := by omega

#print axioms sorted
#print axioms deleteBudget
#print axioms average
#print axioms noClique
end Extraction
