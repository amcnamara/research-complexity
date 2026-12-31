import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/-!
Numerical elimination for the global divergent-space argument. The two
rank counts and the dimension of the independent demands are hypotheses.
All dimensions are viewed as real numbers.
-/
namespace SLQMetric

/-- In (34) the allowed divergent span cannot cover the targets in (35). -/
theorem sharedDeficit (D m r b k g : ℝ) (hm : 0 < m) (hb : 0 ≤ b)
    (masks : 100*m ≤ D) (erase : 8*r ≤ m) (localK : 4*k ≤ m)
    (shared : 100*g ≤ m*D)
    (rank : (m-r)*(b-r) ≤ k*b + g) : r+m+b < D/5 := by
  have h1 := mul_le_mul_of_nonneg_right localK hb
  have h2 := mul_le_mul_of_nonneg_right erase hb
  have h3 := mul_le_mul_of_nonneg_left erase hm.le
  have h4 := mul_le_mul_of_nonneg_left masks hm.le
  apply lt_of_mul_lt_mul_left _ hm.le
  linarith only [h1,h2,h3,h4,rank,shared,sq_nonneg r,mul_pos hm hm]

/-- Joint estimate from the two deficits in (38), allowing different
bases for their respective parameter counts. -/
theorem blockDeficit (D h r b k g p : ℝ) (hd : 0 < D) (hh : 0 < h)
    (hb : 0 ≤ b) (hk : 0 ≤ k) (hg : 0 ≤ g)
    (block : h = 4*k) (side : 16*k ≤ D) (erase : 65536*r ≤ D)
    (shared : 65536*g ≤ h*D)
    (rankW : h*(b-3*p) ≤ k*b+g) (rankA : (D-r)*(p-r) ≤ k*b+g) :
    1000*b < D ∧ 500*(r+b) ≤ D := by
  have cost : b/4 ≤ p + D/(3*65536) := by
    apply le_of_mul_le_mul_left _ hh
    linarith only [shared,rankW,congrArg (fun z : ℝ => z*b) block]
  have costA : D/2*(p-r) ≤ k*b+g := by
    by_cases hp : p ≤ r
    · exact (mul_nonpos_of_nonneg_of_nonpos (by linarith) (sub_nonpos.mpr hp)).trans
        (add_nonneg (mul_nonneg hk hb) hg)
    exact (mul_le_mul_of_nonneg_right (show D/2 ≤ D-r by linarith)
      (sub_nonneg.mpr (le_of_not_ge hp))).trans rankA
  have bound : 1000*b < D := by
    apply lt_of_mul_lt_mul_left _ hd.le
    linarith only [costA,shared,mul_pos hd hd,
      mul_le_mul_of_nonneg_left cost hd.le, mul_le_mul_of_nonneg_left erase hd.le,
      mul_le_mul_of_nonneg_right side hb,
      mul_le_mul_of_nonneg_right (show h ≤ D by linarith) hd.le]
  exact ⟨bound, by linarith⟩

/-- The remaining bounded representatives cannot give (40). -/
theorem residualDeficit (D u t k g r b : ℝ) (hd : 0 < D)
    (side : 8*u ≤ D) (many : D ≤ 6*t) (hb : 0 ≤ b)
    (width : k ≤ D) (shared : 65536*g ≤ D*D)
    (few : 1000*b ≤ D) (small : 500*(r+b) ≤ D)
    (params : D*t ≤ u*t+D*t/8+k*b+g+b*t+(r+b)*(D+t)) : False := by
  have ht : 0 < t := by linarith
  linarith only [shared,params,mul_pos hd ht,
    mul_le_mul_of_nonneg_right side ht.le, mul_le_mul_of_nonneg_left many hd.le,
    mul_le_mul_of_nonneg_right width hb, mul_le_mul_of_nonneg_left few hd.le,
    mul_le_mul_of_nonneg_right few ht.le,
    mul_le_mul_of_nonneg_right small (add_pos hd ht).le]

/-- Equations (43) and (44). The second diverging subspace is in a
preimage of the limiting kernel on the first subspace. -/
theorem summedDeficit (D b p j e r : ℝ) (hd : 0 < D)
    (hj : j ≤ D) (erase : 1024*r ≤ D)
    (rankW : b-p ≤ (b+D)/16384 + p/500) (rankA : p-j ≤ (b+D)/65536)
    (preimage : e ≤ b-j+r) : b ≤ 2*D ∧ 200*(b-j) ≤ D ∧
        150*e ≤ D ∧ 120*(r+e) ≤ D := by
  have hb : b ≤ 2*D := by linarith
  have h : 200*(b-j) ≤ D := by linarith
  exact ⟨hb,h,by linarith,by linarith⟩

/-- The two successive pivot charges in (45). -/
theorem noDistortedFactor (D u t e b r price : ℝ) (hd : 0 < D)
    (side : 1024*u ≤ D) (many : D ≤ 6*t)
    (first : b ≤ 2*D) (he : 0 ≤ e) (second : 150*e ≤ D)
    (small : 120*(r+e) ≤ D) (cost : price ≤ 3*u*D)
    (params : D*t ≤ u*t+D*t/8+price+b*e+e*t+(r+e)*(D+t)) : False := by
  have ht : 0 < t := by linarith
  linarith only [cost,params,mul_pos hd ht,
    mul_le_mul_of_nonneg_right side ht.le, mul_le_mul_of_nonneg_left many hd.le,
    mul_le_mul_of_nonneg_right first he, mul_le_mul_of_nonneg_left second hd.le,
    mul_le_mul_of_nonneg_right side hd.le, mul_le_mul_of_nonneg_right second ht.le,
    mul_le_mul_of_nonneg_right small (add_pos hd ht).le]

#print axioms summedDeficit
#print axioms noDistortedFactor
#print axioms sharedDeficit
#print axioms blockDeficit
#print axioms residualDeficit
end SLQMetric
