import Mathlib.Analysis.Normed.Group.Tannery
import Mathlib.Analysis.SpecificLimits.Basic
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Linarith
open Filter Topology

/- For each description and offset, x is the signed error at that offset
   divided by the common mixed scale. Missing offsets have value zero.
   Neither a rate nor a way to enumerate the small descriptions is required. -/
namespace CensusCheck

-- w is the largest remaining word population divided by the mixed scale.
-- Squaring and clearing the denominator gives the hypothesis below.
theorem weight (k : ℕ) (w : ℝ) (charge : 4 * 4^k * w^2 ≤ k + (1:ℝ)) :
    w ≤ (3/4:ℝ)^k := by
  have cover : (k:ℝ)+1 ≤ 4 * (4 * ((3/4:ℝ)^2))^k := by
    clear charge
    induction k with
    | zero => norm_num
    | succ k ih =>
      rw [pow_succ, Nat.cast_succ]
      have hk := Nat.cast_nonneg (α := ℝ) k
      linarith
  rw [mul_pow, ← pow_mul, Nat.mul_comm 2 k, pow_mul, ← mul_assoc] at cover
  have le := le_of_mul_le_mul_left (charge.trans cover)
    (show (0:ℝ) < 4*4^k from mul_pos (by norm_num) (pow_pos (by norm_num) k))
  exact le_of_sq_le_sq le (pow_nonneg (by norm_num) _)

#print axioms weight

variable {E : Type*}

theorem oneCode {x : ℕ → ℕ → ℝ} {B : ℕ → ℝ} (sumB : Summable B)
    (box : ∀ n i, ‖x n i‖ ≤ B i)
    (fixed : ∀ i, Tendsto (fun n => x n i) atTop (𝓝 0)) :
    Tendsto (fun n => ∑' i, x n i) atTop (𝓝 0) := by
  have h := tendsto_tsum_of_dominated_convergence
    (f := x) (g := fun _ => 0) sumB fixed (Eventually.of_forall box)
  simpa only [tsum_zero] using h

theorem allCodes (size : E → ℕ)
    (finite : ∀ K, {e | size e < K}.Finite) (x : ℕ → E → ℕ → ℝ)
    (box : ∀ n e i, ‖x n e i‖ ≤ (3/4:ℝ)^(size e) * (1/2:ℝ)^i)
    (fixed : ∀ e i, Tendsto (fun n => x n e i) atTop (𝓝 0)) :
    ∀ ε : ℝ, 0 < ε → ∀ᶠ n in atTop, ∀ e, ‖∑' i, x n e i‖ < ε := by
  intro ε pos
  have geo := summable_geometric_of_lt_one
    (show (0:ℝ) ≤ 1/2 by norm_num) (by norm_num)
  have lim : Tendsto (fun k : ℕ => (3/4:ℝ)^k * 2) atTop (𝓝 0) := by
    have pow := tendsto_pow_atTop_nhds_zero_of_lt_one
      (show (0:ℝ) ≤ 3/4 by norm_num) (by norm_num)
    simpa only [zero_mul] using pow.mul_const (2:ℝ)
  obtain ⟨K, big⟩ := eventually_atTop.1 (lim.eventually_lt_const pos)
  have small : ∀ᶠ n in atTop, ∀ e ∈ {e | size e < K}, ‖∑' i, x n e i‖ < ε := by
    apply (eventually_all_finite (finite K)).2
    intro e _
    have h := oneCode (x := fun n i => x n e i)
      (geo.mul_left ((3/4:ℝ)^(size e))) (fun n => box n e) (fixed e)
    exact h.norm.eventually_lt_const (by simpa using pos)
  filter_upwards [small] with n short e
  by_cases h : size e < K
  · exact short e h
  have maj := geo.mul_left ((3/4:ℝ)^(size e))
  have sm := Summable.of_nonneg_of_le (fun i => norm_nonneg (x n e i)) (box n e) maj
  calc
    ‖∑' i, x n e i‖ ≤ ∑' i, ‖x n e i‖ := norm_tsum_le_tsum_norm sm
    _ ≤ ∑' i : ℕ, (3/4:ℝ)^(size e) * (1/2:ℝ)^i := sm.tsum_le_tsum (box n e) maj
    _ = (3/4:ℝ)^(size e) * 2 := by
      rw [tsum_mul_left, tsum_geometric_of_lt_one (by norm_num) (by norm_num)]
      norm_num
    _ < ε := big _ (le_of_not_gt h)

#print axioms oneCode
#print axioms allCodes
end CensusCheck
