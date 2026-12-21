import Mathlib.MeasureTheory.Measure.Haar.NormedSpace

namespace PhaseParity

theorem overlap (a b c t : ℝ)
    (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 ≤ c) (ht : 0 ≤ t) :
    min ((a+b+c)/3) t ≤ min a t + min b t + min c t := by
  simp only [min_def]
  split_ifs <;> linarith

theorem affinity (z f w : ℝ) (h : w/3 ≤ f)
    (hn : 0 ≤ w) (h' : f^2 ≤ 2*z) :
    w^2/18 ≤ z := by
  nlinarith [sq_le_sq' (show -f ≤ w/3 by linarith) h]

theorem covariance (r : ℝ) :
    r^2/3-(r/3)^2 = 2*r^2/9 := by ring

theorem lower (r g : ℝ) :
    (3*r/8-g)/3 = r/8-g/3 := by ring

#print axioms overlap
#print axioms affinity
#print axioms covariance
#print axioms lower
end PhaseParity
