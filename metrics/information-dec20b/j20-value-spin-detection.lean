import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace SpinDetection

/-- For any probability weights, clipping from below in the order of
    densities leaves exactly the missing mass as the absolute error. -/
theorem clipMass {ι : Type} (s : Finset ι) (q L B : ι → ℝ)
    (mass : ∑ i ∈ s, q i * L i = 1)
    (le : ∀ i ∈ s, B i ≤ L i) :
    ∑ i ∈ s, q i * |L i - B i| = 1 - ∑ i ∈ s, q i * B i := by
  calc
    _ = ∑ i ∈ s, (q i * L i - q i * B i) := by
      refine Finset.sum_congr rfl ?_
      intro i hi
      rw [abs_of_nonneg (sub_nonneg.mpr (le i hi)), mul_sub]
    _ = _ := by rw [Finset.sum_sub_distrib, mass]

theorem clipLipschitz (L B : ℝ) (le : B ≤ L) :
    0 ≤ max (1-B) 0 - max (1-L) 0 ∧
    max (1-B) 0 - max (1-L) 0 ≤ L-B := by
  rcases le_total L 1 with h|h
  · rw [max_eq_left (by linarith : 0 ≤ 1-B), max_eq_left (by linarith : 0 ≤ 1-L)]
    constructor <;> linarith
  rw [max_eq_right (by linarith : 1-L ≤ 0)]
  constructor
  · simp
  · rw [sub_zero]
    exact max_le (by linarith) (by linarith)

theorem shiftCost (t d : ℝ) :
    t*(t*d/2) - t*(t-1)/2*d = t*d/2 := by ring

theorem squareChaos (z2 zJ j2 d r : ℝ)
    (a : z2 = 1+d/2+r) (b : zJ = d/2) (c : j2 = d/2) :
    z2 - 1 - 2*zJ + j2 = r := by linarith

theorem cubic (r n x : ℝ) (hx : x^2 = 1) :
    (r+x)^3 - (3*(n+1)-2)*(r+x) =
    r^3 - (3*n-2)*r + 3*x*(r^2-n) := by
  have h₁ := congrArg (fun y : ℝ => 3*r*y) hx
  have h₂ := congrArg (fun y : ℝ => x*y) hx
  dsimp at h₁ h₂
  linarith

#print axioms clipMass
#print axioms clipLipschitz
#print axioms shiftCost
#print axioms squareChaos
#print axioms cubic

end SpinDetection
