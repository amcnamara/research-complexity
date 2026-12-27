import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/- Selected numerical and logical implications in rows.md.
   No formalization of the circuit construction or the seed distribution. -/
namespace DistinctRows
open Real Finset

/-- Keeping H only on groups touched by at least one pair is valid
simultaneously for all pair addresses. -/
theorem sharedMask {E : Type*} (hit : E → Prop) (e : E) (entry : Prop) :
    (hit e ∧ ((∃ j, hit j) ∧ entry)) ↔ hit e ∧ entry :=
  ⟨fun h => ⟨h.1, h.2.2⟩, fun h => ⟨h.1, ⟨e, h.1⟩, h.2⟩⟩

/-- The marginal probability of a clean group, once independence gives
(1-θ)^P. The numerical hypothesis is P θ ≤ (1-θ)(T-1)/2. -/
theorem cleanLower {P : ℕ} {θ T : ℝ} (hlt : θ < 1)
    (h : (P : ℝ)*θ ≤ (1-θ)*((T-1)/2)) :
    exp (-(T-1)/2) ≤ (1-θ)^P := by
  have hpos := sub_pos.mpr hlt
  have hlog := log_le_sub_one_of_pos (inv_pos.mpr hpos)
  rw [log_inv] at hlog
  have h1 : (P : ℝ)*((1-θ)⁻¹-1) ≤ (T-1)/2 := by
    apply le_of_mul_le_mul_left _ hpos
    rw [mul_left_comm, mul_sub (1-θ), mul_inv_cancel₀ hpos.ne', mul_one]
    linarith
  rw [← exp_log (pow_pos hpos P), log_pow, exp_le_exp]
  linarith only [mul_le_mul_of_nonneg_left hlog (Nat.cast_nonneg P), h1]

/-- Exponential Markov step on a finite seed space. For the two tails use
the scores -C and (log 2) Z, respectively. -/
theorem tail {ι : Type*} (I bad : Finset ι) (hbad : bad ⊆ I)
    (mass score : ι → ℝ) (hmass : ∀ i ∈ I, 0 ≤ mass i)
    (threshold upper : ℝ) (hevent : ∀ i ∈ bad, threshold ≤ score i)
    (hmgf : ∑ i ∈ I, mass i * exp (score i) ≤ exp upper) :
    ∑ i ∈ bad, mass i ≤ exp (upper - threshold) := by
  rw [exp_sub, le_div_iff₀ (exp_pos _), Finset.sum_mul]
  calc
    _ ≤ ∑ i ∈ bad, mass i * exp (score i) := by
      refine sum_le_sum fun i hi => ?_
      exact mul_le_mul_of_nonneg_left (exp_le_exp.mpr (hevent i hi)) (hmass i (hbad hi))
    _ ≤ ∑ i ∈ I, mass i * exp (score i) := by
      exact sum_le_sum_of_subset_of_nonneg hbad (fun i hi _ => mul_nonneg (hmass i hi) (exp_pos _).le)
    _ ≤ _ := hmgf

/-- The finite slack needed to assemble the witness from its row and mask
budgets. Overhead includes the subset banks, input negations and constants. -/
theorem witnessCost {s δ mask overhead rows kept perRow : ℝ}
    (hs : 0 < s) (hδ : 0 < δ) (hle : δ ≤ 1) (hcost : 0 ≤ perRow)
    (hmask : mask ≤ δ*s/32) (hsmall : overhead ≤ δ*s/8)
    (hrows : kept ≤ (1-δ/2)*rows)
    (hfull : rows*perRow ≤ s*(1+δ/4)) :
    mask + kept*perRow + overhead < s := by
  have hpos : 0 ≤ 1-δ/2 := by linarith
  have h1 := mul_le_mul_of_nonneg_right hrows hcost
  have h2 := mul_le_mul_of_nonneg_left hfull hpos
  nlinarith only [hmask, hsmall, h1, h2, mul_pos hδ hs,
    mul_nonneg (sq_nonneg δ) hs.le]

#print axioms sharedMask
#print axioms cleanLower
#print axioms tail
#print axioms witnessCost
end DistinctRows
