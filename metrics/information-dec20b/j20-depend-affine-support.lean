import Mathlib.MeasureTheory.Measure.Haar.NormedSpace

namespace AffineSupport
open Finset

/-- A closed chain of translated posterior odds. The same letter can
occur at multiple steps. Only errors on the chosen states are bounded. -/
theorem odds (m : ℕ) (p h l o : ℕ → ℝ) (d e : ℝ)
    (fields : ∑ j ∈ range m, h j = 0) (closed : l m = l 0)
    (kernel : ∀ j, o j = h j + d * p j + (l (j+1) - l j))
    (good : ∀ j ∈ range m, |p j - o j| ≤ e) :
    |(1-d) * ∑ j ∈ range m, p j| ≤ m * e := by
  have hh : ∑ j ∈ range m, o j = d * ∑ j ∈ range m, p j := by
    simp_rw [kernel]
    rw [sum_add_distrib, sum_add_distrib, fields, sum_range_sub, closed, ← mul_sum]
    ring
  have hd : (1-d) * ∑ j ∈ range m, p j = ∑ j ∈ range m, (p j - o j) := by
    rw [sum_sub_distrib, hh]
    ring
  rw [hd]
  apply le_trans (abs_sum_le_sum_abs _ _)
  simpa using sum_le_sum good

/-- A sublinear reserve absorbs rounding and drift. -/
theorem reserve (n m t u p a : ℝ) (hp : a ≤ p) (hm : 0 ≤ m)
    (gap : |t - n*p| + 1 ≤ m*a)
    (rounding : u ≤ (n-m)*p + 1) : u ≤ t := by
  have h := mul_le_mul_of_nonneg_left hp hm
  linarith [neg_le_abs (t - n*p)]

/-- In the incidence graph of the two triangles, all circulations
are multiples of (1,-1,1,-2,1,-1,1) in the chosen edge order. -/
theorem bridge (a b c d e f g : ℤ)
    (h0 : a+c+d=0) (h1 : a+b=0) (h2 : b+c=0)
    (h3 : d+e+g=0) (h4 : e+f=0) (h5 : f+g=0) :
    b = -a ∧ c = a ∧ d = -2*a ∧ e = a ∧ f = -a ∧ g = a := by
  repeat' constructor
  all_goals omega

/-- Weight on the extra bit is affine in the incidence vector if the
letter field comes from an ambient polynomial of degree at most two. -/
theorem missing (u a b c d e f : ℝ) :
    (u+a+b) - (u+b+c) + (u+c+a) - 2*(u+a+d)
    + (u+d+e) - (u+e+f) + (u+f+d) = 0 := by ring

#print axioms odds
#print axioms reserve
#print axioms bridge
#print axioms missing
end AffineSupport
