import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace ManyClasses

open Finset

/-- All D quantiles have the same conditional mass at a fixed remainder
pattern. No independence between classes is required. -/
theorem averaged_mean {ι κ : Type*} (S : Finset ι) (J : Finset κ)
    (p : ι → ℝ) (g : ι → κ → ℝ) (D A r : ℝ) (hd : D ≠ 0)
    (size : (J.card : ℝ) = D)
    (target : ∀ j ∈ J, ∑ i ∈ S, p i * g i j = r) :
    ∑ i ∈ S, p i * (A / D * ∑ j ∈ J, g i j) = A * r := by
  have distribute (i : ι) :
      p i * (A / D * ∑ j ∈ J, g i j) =
      A / D * ∑ j ∈ J, p i * g i j := by
    rw [← mul_sum]
    ring
  simp_rw [distribute]
  rw [← mul_sum, sum_comm, sum_congr rfl target, sum_const, nsmul_eq_mul, size]
  field_simp
  ring

/-- If incidence is constant among the large labels given a remainder
pattern, summing all those incidences determines it. -/
theorem large_label (total selected mass incidence : ℝ) (ht : total ≠ 0)
    (sum : total * incidence = selected * mass) :
    incidence = selected / total * mass := by
  field_simp
  linarith

/-- Every specified label, including a remainder label, has the same
mean incidence after the pattern is averaged. -/
theorem pattern_mean {ι : Type*} (S : Finset ι) (p fraction : ι → ℝ)
    (r s Q : ℝ) (h : ∑ i ∈ S, p i * fraction i = s / Q) :
    ∑ i ∈ S, p i * (fraction i * r) = s / Q * r := by
  simp_rw [← mul_assoc]
  rw [← sum_mul, h]

/-- Ratio between successive sample sizes for a single marked class.
The common population denominator is D*N. -/
theorem drift_ratio (N D h i : ℝ) (top : h+1-i ≠ 0) (left : D*N-h ≠ 0) :
    ((D-1)*N-h+i)/(h+1-i) * ((h+1)/(D*N-h)) - 1 =
    ((D*N+1)*i-(h+1)*N)/((h+1-i)*(D*N-h)) := by
  field_simp
  ring

/-- Two uniform layers repair a total and an arbitrary common incidence.
No condition on the sizes of the separate classes enters this step. -/
theorem two_layers (Q s T I : ℝ) (hq : Q ≠ 0) :
    let M := Q*I - (s-1)*T
    let N := s*T - Q*I
    M+N = T ∧ (s*M+(s-1)*N)/Q = I := by
  dsimp
  constructor
  · ring
  · field_simp
    ring

/-- One transfer against a general affine functional of the whole count
vector. The same identity works when both decrements are at one label. -/
theorem weighted_transfer (d W U V J a b c : ℝ)
    (hu : U ≠ 0) (hv : V ≠ 0) (hj : J ≠ 0) :
    U*(d*W/U)*(a-b) + V*(d*W/V)*(a-c) - J*(d*W/J)*(a-b-c) =
      W*d*a := by
  field_simp
  ring

/-- At the end of the pass the singleton columns read off their own
coordinates. All class sizes here are actual integers. -/
theorem last_columns {ι : Type*} (S : Finset ι) (N Z : ι → ℤ) (T : ℤ)
    (a : ℝ) (x : ι → ℝ)
    (total : a + ∑ i ∈ S, (N i : ℝ)*x i = T)
    (inc : ∀ i ∈ S, x i = Z i) :
    a = ((T - ∑ i ∈ S, N i * Z i : ℤ) : ℝ) := by
  have eq : ∑ i ∈ S, (N i : ℝ)*x i = ∑ i ∈ S, (N i : ℝ)*(Z i : ℝ) := by
    apply sum_congr rfl
    intro i hi
    rw [inc i hi]
  rw [eq] at total
  push_cast
  linarith

#print axioms averaged_mean
#print axioms large_label
#print axioms pattern_mean
#print axioms drift_ratio
#print axioms two_layers
#print axioms weighted_transfer
#print axioms last_columns

end ManyClasses
