import Mathlib.Algebra.GeomSum
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/- Numerical steps in the affine-cell argument. See fiber.md for the construction. -/
namespace DistinctFiber
open Finset Real

/-- First-mismatch weights at a node of relative codimension d.
Here v = z / 2, so 2 * v - 1 = v * (1/2)^r. -/
theorem mismatch {r d : ℕ} {v : ℝ} (hd : d ≤ r) (hhalf : 1/2 ≤ v)
    (hv : v < 1) (hz : 2 * v - 1 = v * (1/2)^r) :
    ∑ i ∈ range d, v^(i+1) ≤ 1 := by
  have hv0 : 0 ≤ v := by linarith
  have hp : (1/2 : ℝ)^r ≤ v^d :=
    (pow_le_pow_of_le_one (by norm_num : (0 : ℝ) ≤ 1/2) (by norm_num) hd).trans
      (pow_le_pow_left₀ (by norm_num) hhalf d)
  have h := mul_le_mul_of_nonneg_left hp hv0
  simp_rw [pow_succ]
  rw [← Finset.sum_mul]
  apply le_of_mul_le_mul_right _ (sub_pos.mpr hv)
  have he := geom_sum_mul v d
  nlinarith only [congrArg (fun x => v * x) he, hz, h]

/-- A weighted tangent bound. No normalization is needed. -/
theorem tangent {ι : Type*} (I : Finset ι) (μ J : ι → ℝ)
    (hμ : ∀ i ∈ I, 0 ≤ μ i) {t l : ℝ} (hl : 0 ≤ l)
    (ht : t * (∑ i ∈ I, μ i) ≤ ∑ i ∈ I, μ i * J i) :
    (∑ i ∈ I, μ i) * exp (t*l) ≤ ∑ i ∈ I, μ i * exp (J i*l) := by
  calc
    _ ≤ ((∑ i ∈ I, μ i) + ((∑ i ∈ I, μ i * J i) - t * ∑ i ∈ I, μ i) * l)
        * exp (t*l) := by
      apply mul_le_mul_of_nonneg_right _ (exp_pos _).le
      exact le_add_of_nonneg_right (mul_nonneg (sub_nonneg.mpr ht) hl)
    _ = ∑ i ∈ I, ((μ i + (μ i * J i - t * μ i) * l) * exp (t*l)) := by
      rw [← sum_mul, sum_add_distrib, ← sum_mul, sum_sub_distrib, ← mul_sum]
    _ ≤ _ := by
      refine Finset.sum_le_sum fun i hi => ?_
      have h := mul_le_mul_of_nonneg_left (add_one_le_exp (J i*l-t*l)) (hμ i hi)
      have h' := mul_le_mul_of_nonneg_right h (exp_pos (t*l)).le
      rw [mul_assoc (μ i) (exp _) _, ← exp_add, sub_add_cancel] at h'
      exact le_trans (le_of_eq (by ring)) h'

/-- Equation (1) for finite weighted cells, assuming the geometric partition
budget and the summed one-sided density bound. The masses include seed weights. -/
theorem imageBound {ι : Type*} (I : Finset ι) (μ J : ι → ℝ)
    (hμ : ∀ i ∈ I, 0 ≤ μ i) {p a b u s m z K : ℝ}
    (hp : 0 < p) (ha : 0 < a) (hm : 0 < m) (hz : 1 ≤ z)
    (hu : u = p*a + (1-p)*b) (hs : ∑ i ∈ I, μ i = s)
    (hpa : p*a ≤ s) (hsu : s ≤ u)
    (hdensity : p*a ≤ p*(s + (∑ i ∈ I, μ i * J i) / m))
    (hpartition : ∑ i ∈ I, μ i * exp (J i * log z) ≤ K) :
    p*a * exp (m*(1-p)*(a-b)/u * log z) ≤ K := by
  have hu0 := lt_of_lt_of_le (mul_pos hp ha) (hpa.trans hsu)
  have ht : m*(1-p)*(a-b)/u * (∑ i ∈ I, μ i) ≤ ∑ i ∈ I, μ i * J i := by
    rw [hs, div_mul_eq_mul_div, div_le_iff₀ hu0]
    have h1 : a - s ≤ (∑ i ∈ I, μ i * J i) / m := by
      linarith only [le_of_mul_le_mul_left hdensity hp]
    have h2 := mul_le_mul_of_nonneg_right ((le_div_iff₀ hm).mp h1) hu0.le
    have h3 : m*(1-p)*(a-b) = m*(a-u) := by rw [hu]; ring
    rw [h3]
    nlinarith only [h2, mul_le_mul_of_nonneg_left hsu (mul_pos hm ha).le]
  apply le_trans _ ((tangent I μ J hμ (log_nonneg hz) ht).trans hpartition)
  rw [hs]
  exact mul_le_mul_of_nonneg_right hpa (exp_pos _).le

#print axioms mismatch
#print axioms tangent
#print axioms imageBound
end DistinctFiber
