import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Identified

def clip (l x u : ℝ) : ℝ := max l (min x u)

theorem start {l x u : ℝ} (hx : l ≤ x) (hu : x ≤ u) : clip l x u = x := by
  simp only [clip, min_eq_left hu, max_eq_right hx]

theorem raise (l x u v : ℝ) :
    max (clip l x u) v = clip (max l v) x (max u v) := by
  unfold clip
  rw [min_max_distrib_left]
  have h : min x v ≤ max l v := le_trans (min_le_right _ _) (le_max_right _ _)
  conv_rhs => rw [max_comm (min x u), ← max_assoc, max_eq_left h]
  rw [max_assoc, max_comm (min x u), ← max_assoc]

theorem increasing (l x u a b : ℝ) (h : 0 ≤ a) :
    a * clip l x u + b = clip (a*l+b) (a*x+b) (a*u+b) := by
  have H : Monotone (fun y : ℝ => a*y+b) :=
    fun _ _ e => add_le_add (mul_le_mul_of_nonneg_left e h) le_rfl
  unfold clip
  exact H.map_max.trans (congrArg (max (a*l+b)) H.map_min)

theorem decreasing (l x u a b : ℝ) (h : a ≤ 0) (hu : l ≤ u) :
    a * clip l x u + b = clip (a*u+b) (a*x+b) (a*l+b) := by
  have H : Antitone (fun y : ℝ => a*y+b) :=
    fun _ _ e => add_le_add (mul_le_mul_of_nonpos_left e h) le_rfl
  unfold clip
  have hu' : a*u+b ≤ a*l+b := H hu
  refine H.map_max.trans ?_
  refine (congrArg (min (a*l+b)) H.map_min).trans ?_
  change min (a*l+b) (max (a*x+b) (a*u+b)) = _
  rw [min_max_distrib_left, min_eq_right hu', max_comm, min_comm]

/-- Knots of the two lower branches and upper context, after a centroid cut. -/
theorem budget (x y z s : ℕ) (hs : 3 ≤ s)
    (hx : 2*x ≤ s) (hy : 2*y ≤ s) (hz : 2*z ≤ s) (ht : x+y+z ≤ s) :
    6*x^4 + 6*y^4 + 9*z^4 + 5 ≤ s^4 := by
  have scale (v : ℕ) (hv : 2*v ≤ s) : 8*v^4 ≤ s^3*v := by
    calc
      8*v^4 = (2*v)^3*v := by ring
      _ ≤ s^3*v := Nat.mul_le_mul_right v (Nat.pow_le_pow_left hv 3)
  have hsum : 12*x+12*y+18*z ≤ 15*s := by omega
  have hmul := Nat.mul_le_mul_left (s^3) hsum
  have base : 81 ≤ s^4 := Nat.pow_le_pow_left hs 4
  linarith only [base, scale x hx, scale y hy, scale z hz, hmul]

#print axioms start
#print axioms raise
#print axioms increasing
#print axioms decreasing
#print axioms budget

end Identified
