import Mathlib.MeasureTheory.Integral.IntervalIntegral.FundThmCalculus
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Analysis.Calculus.Deriv.Pow
import Mathlib.Tactic.Ring

/-! The polynomial repair of the capacity count, with no divisions by local factors. -/
noncomputable section
namespace PairRepair
open Finset MeasureTheory

/-- Difference (4), with y standing for 2^(-a) at a positive count. -/
def positive (a y v : ℝ) :=
  (1-v)*(-1+4*y) - (2-a)*(1+v-4*v*y)

theorem step (a y v : ℝ) :
    positive (a+1) (y/2) v - positive a y v =
      1+v-(2+4*v)*y+2*v*a*y := by
  unfold positive
  ring

variable {ι : Type*} [DecidableEq ι]

def charge (s : Finset ι) (n : ℕ) (d : ι → ℝ) (f g : ι → ℝ → ℝ) (x : ℝ) :=
  x^n * (((↑(n+1 : ℕ) : ℝ) + ∑ i ∈ s, d i) * (∏ i ∈ s, f i x) +
    ∑ i ∈ s, (x * g i x - d i * f i x) * ∏ j ∈ s.erase i, f j x)

theorem differentiate (s : Finset ι) (n : ℕ) (d : ι → ℝ) (f g : ι → ℝ → ℝ) (x : ℝ)
    (hf : ∀ i ∈ s, HasDerivAt (f i) (g i x) x) :
    HasDerivAt (fun u => u^(n+1) * ∏ i ∈ s, f i u) (charge s n d f g x) x := by
  have hprod := HasDerivAt.finset_prod (f' := fun i => g i x) hf
  have hz : (∑ i ∈ s, (x * g i x - d i * f i x) * ∏ j ∈ s.erase i, f j x) =
      x * (∑ i ∈ s, (∏ j ∈ s.erase i, f j x) * g i x) -
        (∑ i ∈ s, d i) * (∏ j ∈ s, f j x) := by
    rw [mul_sum, sum_mul, ← sum_sub_distrib]
    apply sum_congr rfl
    intro i hi
    rw [← mul_prod_erase s (fun j => f j x) hi]
    ring
  convert (hasDerivAt_pow (n+1) x).mul hprod using 1
  unfold charge
  rw [hz, pow_succ, Nat.add_sub_cancel]
  simp only [smul_eq_mul]
  ring

/-- Identity (3), with n+1 in place of its positive surplus n. -/
theorem identity (s : Finset ι) (n : ℕ) (d : ι → ℝ) (f g : ι → ℝ → ℝ)
    (hf : ∀ x, ∀ i ∈ s, HasDerivAt (f i) (g i x) x)
    (h1 : ∀ i ∈ s, f i 1 = 1) (hc : Continuous (charge s n d f g)) :
    (∫ x in (0:ℝ)..1, charge s n d f g x) = 1 := by
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt
    (fun x _ => differentiate s n d f g x (hf x)) (hc.intervalIntegrable 0 1)]
  simp [prod_eq_one h1]

#print axioms step
#print axioms differentiate
#print axioms identity
end PairRepair
