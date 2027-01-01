import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

/- Arithmetic used in the unit Hamming example. The maximal pairing,
   interpretation of the support and rectangle count are hand arguments. -/
namespace UnitCubeComparison

theorem direct (s t j : ℝ) (hs : s ^ 2 = s) (ht : t ^ 2 = t) :
    t * (1 - s) + (s - t) * j + j * (j - 1) / 2 =
    (s - t + j) * (s - 1 - t + j) / 2 := by
  linarith

theorem coordinate (w z l : ℝ) :
    w * l + w * (1-z) + (1-w) * z =
      z * l + w * (1-z) * (1+l) + (1-w) * z * (1-l) := by
  ring

theorem missing_pair (a b : ℝ) :
    2 * (1-a) + 2 * (1-b) + 2 * a*b = 2 + 2 * (1-a)*(1-b) := by
  ring

theorem remainder (m e p u : ℕ) (hs : m = 2*p+u)
    (hclique : u * (u-1) ≤ 2*e) : m ≤ 1+e+2*p := by
  by_cases hu : u ≤ 1
  · omega
  have h : 2 * (u-1) ≤ 2*e :=
    (Nat.mul_le_mul_right _ (show 2 ≤ u by omega)).trans hclique
  omega

theorem before_tie (α : ℝ) (h : α ≤ 1/2) :
    0 ≤ (1-α)*1 + α*(-1) ∧ (1-α)*(-1) + α*1 ≤ 0 := by
  constructor <;> linarith

#print axioms direct
#print axioms coordinate
#print axioms missing_pair
#print axioms remainder
#print axioms before_tie
end UnitCubeComparison
