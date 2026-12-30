import Mathlib.Analysis.SpecificLimits.Basic

namespace MixedPrice
open Filter Topology Finset

variable {G : ℕ}

private theorem affine (z : ℝ → Fin G → ℝ) (h c : Fin G → ℝ)
    (l b : ℝ) (I : Finset (Fin G))
    (prev : ∀ j ∈ I, Tendsto (fun t => z t j / t) atTop (𝓝 (h j))) :
    Tendsto (fun t => (t*l + b + ∑ j ∈ I, c j * z t j) / t)
      atTop (𝓝 (l + ∑ j ∈ I, c j * h j)) := by
  have bias : Tendsto (fun t : ℝ => b / t) atTop (𝓝 0) :=
    tendsto_const_nhds.div_atTop tendsto_id
  have acc : Tendsto (fun t => ∑ j ∈ I, c j * (z t j / t))
      atTop (𝓝 (∑ j ∈ I, c j * h j)) :=
    tendsto_finset_sum I fun j hj => tendsto_const_nhds.mul (prev j hj)
  have total := ((tendsto_const_nhds (x := l)).add bias).add acc
  rw [add_zero] at total
  apply total.congr'
  filter_upwards [eventually_gt_atTop (0 : ℝ)] with t ht
  rw [add_div, add_div, mul_div_cancel_left₀ l ht.ne']
  simp only [div_eq_mul_inv, sum_mul, mul_assoc]

/-- One arbitrary direction. z t are the original hinges at scale t,
h are the hinges on the same ordered graph at unit scale without biases.
The output approximates t times the desired value with bounded error. -/
theorem removeBias (z : ℝ → Fin G → ℝ) (h d b o : Fin G → ℝ)
    (N : Fin G → Fin G → ℝ) (l c target K : ℝ)
    (biased : ∀ t > 0, ∀ i, z t i =
      max (t*d i + b i + ∑ j ∈ univ.filter (fun j => j < i), N i j * z t j) 0)
    (plain : ∀ i, h i = max (d i + ∑ j ∈ univ.filter (fun j => j < i), N i j * h j) 0)
    (err : ∀ t > 0, |(t*l + c + ∑ j, o j * z t j) - t*target| ≤ K) :
    l + ∑ j, o j * h j = target := by
  have hinge (i : Fin G) : Tendsto (fun t => z t i / t) atTop (𝓝 (h i)) := by
    induction i using WellFoundedLT.induction with
    | ind i ih =>
      have gap := affine z h (N i) (d i) (b i) (univ.filter (fun j => j < i))
        (fun j hj => ih j ((mem_filter.mp hj).2))
      rw [plain i]
      apply (gap.max (tendsto_const_nhds (x := (0 : ℝ)))).congr'
      filter_upwards [eventually_gt_atTop (0 : ℝ)] with t ht
      rw [biased t ht i, ← max_div_div_right ht.le, zero_div]
  have out := affine z h o l c univ (fun j _ => hinge j)
  have upper : Tendsto (fun t : ℝ => K / t) atTop (𝓝 0) :=
    tendsto_const_nhds.div_atTop tendsto_id
  apply sub_eq_zero.mp
  apply abs_nonpos_iff.mp
  apply le_of_tendsto_of_tendsto (out.sub (tendsto_const_nhds (x := target))).abs upper
  filter_upwards [eventually_gt_atTop (0 : ℝ)] with t ht
  have bound := div_le_div_of_nonneg_right (err t ht) ht.le
  have hdiv (x : ℝ) : |x| / t = |x / t| := by rw [abs_div, abs_of_pos ht]
  rw [hdiv, sub_div, mul_div_cancel_left₀ target ht.ne'] at bound
  exact bound

#print axioms removeBias
end MixedPrice
