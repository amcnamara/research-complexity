import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

/-! The extremal subset and the costs of the selected response spaces.
Cardinalities passed to the first three statements are base-two logarithms. -/
namespace ResponseSpaces
open Finset

/-- A cell of maximum score among subsets of the remaining points. -/
theorem cell {ι : Type} (s : Finset ι) (w : ι) (hw : w ∈ s)
    (mass rk : ι → ℝ) (d θ : ℝ) (big : 3*d/4 ≤ mass w)
    (cost : θ * rk w ≤ d/4) (nonneg : ∀ x ∈ s, 0 ≤ θ * rk x) :
    ∃ y ∈ s, d/2 ≤ mass y ∧
      ∀ z ∈ s, θ * (rk y - rk z) ≤ mass y - mass z := by
  obtain ⟨y, hy, top⟩ := s.exists_max_image (fun x => mass x - θ * rk x) ⟨w, hw⟩
  refine ⟨y, hy, ?_, ?_⟩
  · have h : mass w - θ * rk w ≤ mass y - θ * rk y := top w hw
    linarith [nonneg y hy]
  · intro z hz
    have h : mass z - θ * rk z ≤ mass y - θ * rk y := top z hz
    linarith

/-- A subset with sufficient conditional mass cannot lose many coordinates. -/
theorem joint (r d L j a b q q' u : ℝ)
    (pos : 0 < r) (dp : 0 < d)
    (drop : d/(4*r) * (q - q') ≤ a - b)
    (prob : a - b ≤ j * L) (zero : u ≤ q - q') :
    u ≤ 4 * L * (j * r/d) := by
  have h := (mul_le_mul_of_nonneg_left zero (div_pos dp (by positivity : 0 < 4*r)).le).trans
    (drop.trans prob)
  rw [div_mul_eq_mul_div] at h
  have h' := (div_le_iff₀ (by positivity : 0 < 4*r)).mp h
  rw [← mul_div_assoc, le_div_iff₀ dp]
  linarith

/-- Different sets of payloads may use different cells, with charges added. -/
theorem account {ι : Type} (s : Finset ι) (dim cost : ι → ℝ) (m d L : ℝ)
    (dp : 0 ≤ d) (cover : m ≤ ∑ i ∈ s, dim i)
    (local_bound : ∀ i ∈ s, (d/2) * dim i ≤ 4 * L * cost i) :
    d * m ≤ 8 * L * ∑ i ∈ s, cost i := by
  have h := sum_le_sum local_bound
  rw [← mul_sum, ← mul_sum] at h
  linarith [mul_le_mul_of_nonneg_left cover dp]

/-- In the distinct-control example the two possible scalings have affine inverse. -/
theorem control (x y : ℝ) (hy : y * y = y) :
    (1 + y) * ((1 - y/2) * x) = x := by
  linear_combination (-x / 2) * hy

/-- The off-control gates return the missing free-bit displacement. -/
theorem gates (a v r : ℝ) :
    r * (a-v) + ((1-r) * (1+a) - (1-r)*(1+v)) = a-v := by
  ring

#print axioms cell
#print axioms joint
#print axioms account
#print axioms control
#print axioms gates
end ResponseSpaces
