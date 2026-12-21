import Mathlib.MeasureTheory.Measure.Haar.NormedSpace

open Finset
namespace HiddenCouplings

theorem wideWindow (a b c e : ℝ)
    (h₁ : a ≤ 2/5+e) (h₂ : 7/8*b ≤ 2/5) (h₃ : 7*c ≤ 2/5)
    (he : e ≤ 1/420) :
    1/12 ≤ 1-a-b-c := by
  linarith

theorem fitting (fit error : ℝ)
    (h : fit ≤ 1/8+1/256) (h' : error ≤ 3*fit+2/256+1/256) :
    error ≤ 2/5 := by
  linarith

theorem varianceShift (v t : ℝ) :
    (v+3*t)/2 + (v-t)/2 - v = t := by ring

/-- Unnormalized weights f on the reference and f*r on the alternative. -/
theorem partitionRatio {ι : Type} [Fintype ι] (f r : ι → ℝ)
    (hf : ∀ i, 0 < f i)
    (h' : 0 < ∑ i, f i*r i) :
    (∑ i, (f i*r i / (∑ j, f j*r j))^2 / (f i / (∑ j, f j))) =
    (∑ i, f i*r i^2) * (∑ j, f j) / (∑ j, f j*r j)^2 := by
  rw [sum_mul, sum_div]
  refine sum_congr rfl ?_
  intro i _
  have hi := hf i
  field_simp
  ring

theorem transfer {ι : Type} [Fintype ι] (a b : ι → ℝ)
    (h : ∀ i, 0 < b i) (s : Finset ι) :
    (∑ i ∈ s, a i)^2 ≤ (∑ i, (a i)^2/b i)*(∑ i ∈ s, b i) := by
  have hcs := sum_mul_sq_le_sq_mul_sq s (fun i => a i / Real.sqrt (b i))
    (fun i => Real.sqrt (b i))
  have ht : ∀ i, 0 < Real.sqrt (b i) := fun i => Real.sqrt_pos.mpr (h i)
  have hp : ∀ i, Real.sqrt (b i)^2 = b i := fun i => Real.sq_sqrt (h i).le
  have hc : ∀ i, a i / Real.sqrt (b i) * Real.sqrt (b i) = a i :=
    fun i => div_mul_cancel₀ _ (ht i).ne'
  simp only [hc, div_pow, hp] at hcs
  apply hcs.trans
  refine mul_le_mul_of_nonneg_right ?_ (sum_nonneg fun i _ => (h i).le)
  exact sum_le_sum_of_subset_of_nonneg (subset_univ s)
    (fun i _ _ => div_nonneg (sq_nonneg _) (h i).le)

theorem restrictedAffinity {ι : Type} [Fintype ι] (a b k : ι → ℝ)
    (c : ℝ) (hk : ∀ i, 0 ≤ k i) (hc : ∀ i, k i ≤ c)
    (ha : ∀ i, 0 ≤ a i) (hb : ∀ i, 0 ≤ b i)
    (hp : ∑ i, a i ^ 2 = 1) :
    (∑ i, k i * (a i * b i)) ^ 2 ≤ c ^ 2 * ∑ i, b i ^ 2 := by
  have hz : 0 ≤ ∑ i, k i * (a i * b i) := sum_nonneg fun i _ =>
    mul_nonneg (hk i) (mul_nonneg (ha i) (hb i))
  have hu : ∑ i, k i * (a i * b i) ≤ c * ∑ i, a i * b i := by
    rw [mul_sum]
    exact sum_le_sum fun i _ => mul_le_mul_of_nonneg_right (hc i) (mul_nonneg (ha i) (hb i))
  apply (pow_le_pow_left₀ hz hu 2).trans
  rw [mul_pow]
  have ht := sum_mul_sq_le_sq_mul_sq univ a b
  rw [hp, one_mul] at ht
  exact mul_le_mul_of_nonneg_left ht (sq_nonneg _)

#print axioms restrictedAffinity
#print axioms wideWindow
#print axioms fitting
#print axioms varianceShift
#print axioms partitionRatio
#print axioms transfer

end HiddenCouplings
