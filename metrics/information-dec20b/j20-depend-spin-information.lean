import Mathlib.MeasureTheory.Measure.Haar.NormedSpace

open Finset
namespace SpinInformation

-- Separate predictable and innovation costs using two finite Cauchy bounds.
theorem sector {ι : Type} [Fintype ι] (p h v B : ι → ℝ)
    (a b : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b)
    (hp : (∑ i, p i ^ 2) * (∑ i, h i ^ 2) ≤ a ^ 2)
    (hv : (∑ i, v i ^ 2) * (∑ i, B i ^ 2) ≤ b ^ 2) :
    |∑ i, (p i * h i + v i * B i)| ≤ a + b := by
  rw [sum_add_distrib]
  apply le_trans (abs_add_le _ _)
  have hp' := (sum_mul_sq_le_sq_mul_sq univ p h).trans hp
  have hv' := (sum_mul_sq_le_sq_mul_sq univ v B).trans hv
  exact add_le_add (abs_le.mpr <| abs_le_of_sq_le_sq' hp' ha) (abs_le.mpr <| abs_le_of_sq_le_sq' hv' hb)

-- Polarization at the midpoint: abbreviations a=T(X,X,X), b=T(Y,Y,Y),
-- c=T(X,X,Y), d=T(X,Y,Y).
theorem split (a b c d : ℝ) :
    (a+b)/2 = (a+b+3*c+3*d)/8 + 3*(a+b-c-d)/8 := by ring

-- The grid average of the cosine of a nonnegative integer frequency.
def hit (k : ℕ) : ℝ := if k % 48 = 0 then 1 else 0

theorem filter (k : ℕ) (hk : k ≤ 44) :
    hit k - hit (k+2) + (hit (k+47) - hit (k+3))/2 =
    (if k = 0 then 1 else 0) + (if k = 1 then 1/2 else 0) := by
  have h1 : k % 48 = 0 ↔ k = 0 := by omega
  have h2 : (k+2) % 48 ≠ 0 := by omega
  have h3 : (k+47) % 48 = 0 ↔ k = 1 := by omega
  have h4 : (k+3) % 48 ≠ 0 := by omega
  simp only [hit, h1, h2, h3, h4, if_false, sub_zero]
  split_ifs <;> norm_num

theorem scalar (t x : ℝ) :
    2*t^2*(1+t*x/2) = 2*t^2 + t^3*x := by ring

#print axioms sector
#print axioms split
#print axioms filter
#print axioms scalar
end SpinInformation
