import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Supporting identities in the tied-sum test. The choice of the two bases,
   product bound and ambient face transfers are hand arguments. -/
namespace TiedSwaps
open Finset
variable {ι : Type*} {V : Type*} [AddCommGroup V] [Module ℝ V]

/-- The column correction cannot change the full weighted reading. -/
theorem correct (s : Finset ι) (d : ι → V) (r w : ι → ℝ)
    (L : V →ₗ[ℝ] ℝ) (h : ∑ i ∈ s, w i • d i = 0) :
    ∑ i ∈ s, w i * (r i - L (d i)) = ∑ i ∈ s, w i * r i := by
  have hz : ∑ i ∈ s, w i * L (d i) = 0 := by
    simpa only [map_sum, map_smul, smul_eq_mul, map_zero] using congrArg L h
  simp only [mul_sub, sum_sub_distrib, hz, sub_zero]

/-- One linear interpolant evaluated on the true rows, with the reference
    given by minus the selected column on active rows. -/
theorem tight (d : V) (L R : V →ₗ[ℝ] ℝ) (w r : ℝ)
    (h : L d = -r) : w * (r + R d) = R (w • d) - L (w • d) := by
  rw [map_smul, map_smul, smul_eq_mul, smul_eq_mul, h]
  ring

/-- True row error after replacing a bounded combination of perturbed rows. -/
theorem replaceRows (s : Finset ι) (a y z : ι → ℝ) (Y Z ε : ℝ)
    (ha : ∀ i ∈ s, |a i| ≤ 1)
    (hz : Z = ∑ i ∈ s, a i * z i)
    (he : |Y-Z| + ∑ i ∈ s, |z i-y i| ≤ ε) :
    |Y - ∑ i ∈ s, a i * y i| ≤ ε := by
  have eq : Y - ∑ i ∈ s, a i * y i =
      Y-Z + ∑ i ∈ s, a i * (z i-y i) := by
    simp only [mul_sub, sum_sub_distrib, hz]
    ring
  rw [eq]
  refine (abs_add_le _ _).trans (le_trans ?_ he)
  apply add_le_add le_rfl
  refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum ?_)
  intro i hi
  rw [abs_mul]
  simpa only [one_mul] using mul_le_mul_of_nonneg_right (ha i hi) (abs_nonneg (z i-y i))

theorem residual (y v : V) (L R : V →ₗ[ℝ] ℝ) (ε s : ℝ) (hv : L v = R v)
    (hl : |L (y-v)| ≤ ε) (hr : |R (y-v)| ≤ s*ε) :
    |R y - L y| ≤ (s+1)*ε := by
  have h : R y - L y = R (y-v) - L (y-v) := by
    rw [map_sub, map_sub, hv]
    ring
  rw [h, add_mul, one_mul]
  exact (abs_sub _ _).trans (add_le_add hr hl)

/-- Two-point product estimate before the scalar power-mean bound. -/
theorem oneBit (a b c d : ℝ) :
    (3*(a*c+a*d+b*c))^2 ≤
      ((2*a+b)^2+(a-b)^2)*((2*c+d)^2+(c-d)^2) := by
  have e : ((2*a+b)^2+(a-b)^2)*((2*c+d)^2+(c-d)^2) -
      (3*(a*c+a*d+b*c))^2 = ((2*a+b)*(c-d)+(2*c+d)*(a-b))^2 := by ring
  exact sub_nonneg.mp (e.symm ▸ sq_nonneg _)

/-- Raising the small-rectangle and scalar estimates to powers one and
    seven leaves just the product of the two marginal masses to power four. -/
theorem interpolate (mass bound left right : ℝ)
    (hn : 0 ≤ mass) (hb : mass ≤ bound) (he : mass^7 ≤ (left*right)^4) :
    mass^8 ≤ bound*(left*right)^4 := by
  calc
    mass^8 = mass*mass^7 := by ring
    _ ≤ _ := mul_le_mul hb he (pow_nonneg hn _) (hn.trans hb)

theorem twoLevels (c a b t : ℝ) (u : c+a=0) (v : c+b=0) (w : c+a+b+t=0) :
    a = -c ∧ b = -c ∧ t = c := by
  constructor
  · linarith
  exact ⟨by linarith, by linarith⟩

theorem productPenalty (x y z : ℝ) (hx : x=0 ∨ x=1) (hy : y=0 ∨ y=1)
    (hz : z=0 ∨ z=1) :
    0 ≤ x*y-2*x*z-2*y*z+3*z ∧ (x*y-2*x*z-2*y*z+3*z=0 ↔ z=x*y) := by
  rcases hx with rfl|rfl <;> rcases hy with rfl|rfl <;> rcases hz with rfl|rfl <;>
    norm_num

#print axioms correct
#print axioms tight
#print axioms replaceRows
#print axioms residual
#print axioms oneBit
#print axioms interpolate
#print axioms twoLevels
#print axioms productPenalty
end TiedSwaps
