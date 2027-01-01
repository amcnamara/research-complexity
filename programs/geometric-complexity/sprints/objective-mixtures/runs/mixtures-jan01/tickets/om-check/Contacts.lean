import Mathlib.Data.Fintype.Prod
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Two finite checks for the abstract tables. No regularity is assumed on
   absolute row coefficients. Selection supplies the flatness premise. -/
namespace MixtureContacts
open Finset

variable {R Z : Type*} [Fintype R] [Fintype Z]

/-- Differences from z₀ at the base are gaps. A tie persists on every
    test endpoint. One positive step works on the entire finite family. -/
theorem common_step (z₀ : Z) (gap : Z → ℝ) (move : R → Z → ℝ)
    (T : ℝ → R → Z → ℝ)
    (hg : ∀ z, 0 ≤ gap z)
    (flat : ∀ z, gap z = 0 → ∀ i, move i z = 0)
    (norm : ∀ e : ℝ, 0 < e → e < 1 → ∀ i, 0 ≤ T e i z₀ ∧ ∃ z, T e i z = 0)
    (diff : ∀ e : ℝ, 0 < e → e < 1 → ∀ i z,
      T e i z - T e i z₀ = (1-e)*gap z + e*move i z) :
    ∃ e : ℝ, 0 < e ∧ e < 1 ∧ ∀ i z, (T e i z = 0 ↔ gap z = 0) := by
  let f : R × Z → ℝ := fun p => |move p.1 p.2| / gap p.2
  let C := ∑ p, f p
  have hf : ∀ p, 0 ≤ f p := fun p => div_nonneg (abs_nonneg _) (hg p.2)
  have hC : 0 ≤ C := sum_nonneg fun p _ => hf p
  have hc : 0 < 2+C := by linarith
  let e := (2+C)⁻¹
  have he : 0 < e := inv_pos.mpr hc
  have eq : e*(2+C) = 1 := inv_mul_cancel₀ hc.ne'
  have he' : e < 1 := by nlinarith [mul_nonneg he.le hC]
  refine ⟨e, he, he', ?_⟩
  intro i
  have strict : ∀ z, 0 < gap z → 0 < T e i z := by
    intro z hz
    have le : f (i,z) ≤ C :=
      single_le_sum (f := f) (fun p _ => hf p) (mem_univ (i,z))
    have bound : |move i z| ≤ C * gap z := (div_le_iff₀ hz).mp le
    have aux : 0 ≤ C * gap z + move i z := by
      linarith [neg_le_abs (move i z)]
    have id : T e i z = T e i z₀ + e * gap z + e * (C * gap z + move i z) := by
      linarith [diff e he he' i z, congrArg (fun q : ℝ => q * gap z) eq]
    rw [id]
    exact add_pos_of_pos_of_nonneg
      (add_pos_of_nonneg_of_pos (norm e he he' i).1 (mul_pos he hz))
      (mul_nonneg he.le aux)
  have forward : ∀ z, T e i z = 0 → gap z = 0 := by
    intro z h
    exact ((hg z).eq_or_lt.resolve_right fun lt => (strict z lt).ne h.symm).symm
  have tied : ∀ z, gap z = 0 → T e i z = T e i z₀ := by
    intro z h
    have d := diff e he he' i z
    rw [h, flat z h i, mul_zero, mul_zero, add_zero] at d
    exact sub_eq_zero.mp d
  obtain ⟨v, hv⟩ := (norm e he he' i).2
  intro z
  exact ⟨forward z, fun h => (tied z h).trans ((tied v (forward v hv)).symm.trans hv)⟩

/-- At width zero the variable coordinates contribute affinely. The
    constant coordinates cost zero at pure rows but can a priori charge
    a nonnegative amount at the mixture. At a mixed minimizing column
    every pure offset must consequently be zero. -/
theorem zero_width (μ g h : R → ℝ) (term : R → Z → ℝ) (extra : ℝ)
    (pos : ∀ i, 0 < μ i) (nonneg : ∀ i, 0 ≤ h i) (hx : 0 ≤ extra)
    (pureRows : ∀ i, g i + h i = ∑ j, term i j)
    (mixed : ∑ i, μ i * g i = extra + ∑ j, ∑ i, μ i * term i j) :
    ∀ i, h i = 0 := by
  rw [sum_comm] at mixed
  simp_rw [← mul_sum, ← pureRows, mul_add] at mixed
  rw [sum_add_distrib] at mixed
  intro i
  have le : μ i * h i ≤ ∑ a, μ a * h a :=
    single_le_sum (f := fun a => μ a * h a)
      (fun a _ => mul_nonneg (pos a).le (nonneg a)) (mem_univ i)
  exact le_antisymm (le_of_not_gt fun gt => by linarith [mul_pos (pos i) gt]) (nonneg i)

#print axioms common_step
#print axioms zero_width
end MixtureContacts
