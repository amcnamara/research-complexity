import Mathlib.Combinatorics.SetFamily.Shatter
import Mathlib.Data.Fintype.Powerset
import Mathlib.Data.Real.Basic
import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

/- Lower bound for the empirical Rademacher average of the trace family.
   A sign vector is encoded by its set of positive locations. -/
namespace TraceEntropy
open Finset
open scoped symmDiff
variable {I : Type*} [Fintype I] [DecidableEq I]

def toggle (S : Finset I) : Finset I ≃ Finset I where
  toFun t := t ∆ S
  invFun t := t ∆ S
  left_inv t := symmDiff_symmDiff_cancel_right S t
  right_inv t := symmDiff_symmDiff_cancel_right S t

def reward (t A : Finset I) (i : I) : ℝ :=
  if i ∈ A then (if i ∈ t then 1 else -1) else 0

theorem paired (S t A : Finset I) (matchOn : S ∩ A = S ∩ t) :
    (∑ i, reward t A i) + (∑ i, reward (toggle Sᶜ t) A i)
      = 2 * ((S ∩ t).card : ℝ) := by
  rw [← sum_add_distrib]
  have eq (i : I) : reward t A i + reward (toggle Sᶜ t) A i =
      if i ∈ S ∩ t then (2:ℝ) else 0 := by
    change reward t A i + reward (t ∆ Sᶜ) A i = _
    by_cases hi : i ∈ S
    · have e : i ∈ A ↔ i ∈ t := by
        have a : i ∈ S ∩ A ↔ i ∈ S ∩ t := by rw [matchOn]
        simpa [hi] using a
      by_cases ht : i ∈ t <;> simp [reward, mem_symmDiff, hi, e, ht, one_add_one_eq_two]
    · by_cases ht : i ∈ t <;> by_cases ha : i ∈ A <;>
        simp [reward, mem_symmDiff, hi, ha, ht]
  simp_rw [eq]
  rw [← sum_filter, show univ.filter (fun i => i ∈ S ∩ t) = S ∩ t by ext; simp]
  simp [mul_comm]

theorem shatteredReward (F : Finset (Finset I)) (S : Finset I) (h : F.Shatters S)
    (M : Finset I → ℝ)
    (bound : ∀ t A, A ∈ F → (∑ i, reward t A i) ≤ M t) :
    (Fintype.card (Finset I) : ℝ) * S.card ≤ 2 * ∑ t, M t := by
  have lower (t : Finset I) : 2 * ((S ∩ t).card : ℝ) ≤ M t + M (toggle Sᶜ t) := by
    obtain ⟨A, a, matchOn⟩ := h (inter_subset_left (s₁ := S) (s₂ := t))
    rw [← paired S t A matchOn]
    exact add_le_add (bound t A a) (bound _ A a)
  let allFlip := toggle (univ : Finset I)
  have four (t : Finset I) : 2 * (S.card : ℝ) ≤
      (M t + M (toggle Sᶜ t)) + (M (allFlip t) + M (toggle Sᶜ (allFlip t))) := by
    have c : S ∩ allFlip t = S \ t := by
      change S ∩ (t ∆ univ) = _
      ext
      simp [mem_symmDiff]
    have e : (S ∩ t).card + (S ∩ allFlip t).card = S.card := by
      rw [c, Nat.add_comm, card_sdiff_add_card_inter]
    have e' : ((S ∩ t).card : ℝ) + (S ∩ allFlip t).card = S.card := by exact_mod_cast e
    linarith [lower t, lower (allFlip t)]
  have b := sum_le_sum (s := univ) (fun t _ => four t)
  rw [sum_const, card_univ, nsmul_eq_mul, sum_add_distrib,
    allFlip.sum_comp (fun t => M t + M (toggle Sᶜ t)),
    sum_add_distrib, (toggle Sᶜ).sum_comp M] at b
  linarith

/- Conditional on the sample, take Y to be the maximum absolute
   signed sum and c the log trace term plus the quadratic term. -/
theorem expAverage {Ω : Type*} [Fintype Ω] (Y : Ω → ℝ) (t c : ℝ)
    (mgf : ∑ u, Real.exp (t * Y u) ≤ (Fintype.card Ω : ℝ) * Real.exp c) :
    t * ∑ u, Y u ≤ (Fintype.card Ω : ℝ) * c := by
  have a := sum_le_sum (s := univ)
    (fun u _ => Real.add_one_le_exp (t * Y u - c))
  simp_rw [Real.exp_sub, div_eq_mul_inv] at a
  rw [sum_add_distrib, sum_sub_distrib, ← mul_sum, sum_const, sum_const,
    card_univ, nsmul_eq_mul, nsmul_eq_mul, ← sum_mul, ← div_eq_mul_inv] at a
  have b := (div_le_iff₀ (Real.exp_pos c)).mpr mgf
  linarith

#print axioms expAverage
#print axioms paired
#print axioms shatteredReward
end TraceEntropy
