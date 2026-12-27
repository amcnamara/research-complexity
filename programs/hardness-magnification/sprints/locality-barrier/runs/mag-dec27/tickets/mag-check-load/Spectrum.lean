import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! A finite fourfold sum argument for the independent rank check.
Use unnormalised binary characters, with N the size of the ambient group. -/

namespace SpectrumCheck
open Finset
variable {I V : Type*} [Fintype I] [AddCommMonoid V] [DecidableEq V]

noncomputable def coeff (χ : I → V → ℝ) (A : Finset V) (i : I) : ℝ := ∑ y ∈ A, χ i y

omit [AddCommMonoid V] in
theorem parseval (N : ℝ) (χ : I → V → ℝ) (A : Finset V)
    (orth : ∀ y z, ∑ i, χ i y * χ i z = if y = z then N else 0) :
    ∑ i, (coeff χ A i)^2 = N * A.card := by
  simp only [coeff, sq, sum_mul, mul_sum]
  rw [sum_comm]
  calc
    _ = ∑ y ∈ A, ∑ z ∈ A, if y = z then N else 0 := by
      refine sum_congr rfl fun y _ => ?_
      rw [sum_comm]
      simp [orth]
    _ = _ := by simp [mul_comm]

/-- The large spectrum needs at most twice inverse density squared
many linear equations, as a cross-multiplied inequality. -/
theorem size (N M τ : ℝ) (c : I → ℝ)
    (parse : ∑ i, (c i)^2 = N*M) (cut : 2*N*τ = M^3)
    (hN : 0 ≤ N) :
    (↑(univ.filter fun i => τ ≤ (c i)^2).card : ℝ) * M^3 ≤ 2*N^2*M := by
  let B := univ.filter fun i => τ ≤ (c i)^2
  have h : (B.card : ℝ) * τ ≤ N*M := by
    calc
      _ = ∑ _i ∈ B, τ := by simp
      _ ≤ ∑ i ∈ B, (c i)^2 := sum_le_sum fun _ hi => (mem_filter.mp hi).2
      _ ≤ ∑ i, (c i)^2 := sum_le_sum_of_subset_of_nonneg (subset_univ _) fun i _ _ => sq_nonneg _
      _ = _ := parse
  change (B.card : ℝ) * M^3 ≤ _
  rw [← cut]
  nlinarith [mul_le_mul_of_nonneg_left h hN]

theorem positive (N M τ : ℝ) (c s : I → ℝ) (e : I)
    (parse : ∑ i, (c i)^2 = N*M) (cut : 2*N*τ = M^3)
    (hM : 0 < M) (ht : 0 ≤ τ)
    (triv : c e = M) (unit : s e = 1)
    (sign : ∀ i, -1 ≤ s i) (large : ∀ i, τ ≤ (c i)^2 → s i = 1) :
    0 < ∑ i, (c i)^4 * s i := by
  classical
  have localBound (i : I) :
      (if e = i then M^4 else 0) ≤ (c i)^4*s i + τ*(c i)^2 := by
    split
    · rename_i h
      subst i
      rw [triv, unit, mul_one]
      exact le_add_of_nonneg_right (by positivity)
    · by_cases hi : τ ≤ (c i)^2
      · rw [large i hi]; positivity
      · nlinarith [mul_le_mul_of_nonneg_right (sign i) (show 0 ≤ (c i)^4 by positivity),
                   mul_le_mul_of_nonneg_right (le_of_not_ge hi) (sq_nonneg (c i))]
  have h := sum_le_sum (s := univ) fun i _ => localBound i
  rw [sum_add_distrib, ← mul_sum, parse] at h
  simp only [sum_ite_eq, mem_univ, if_true] at h
  nlinarith [congrArg (fun x : ℝ => x * M) cut, show 0 < M^4 by positivity]

/-- A positive Fourier sum forces an actual representation by four elements
of A. The binary character table identities are explicit hypotheses. -/
theorem four (N : ℝ) (χ : I → V → ℝ) (A : Finset V) (x : V)
    (additive : ∀ i a b, χ i (a + b) = χ i a * χ i b)
    (orth : ∀ y z, ∑ i, χ i y * χ i z = if y = z then N else 0)
    (pos : 0 < ∑ i, (coeff χ A i)^4 * χ i x) :
    ∃ a ∈ A, ∃ b ∈ A, ∃ c ∈ A, ∃ d ∈ A, a+b+c+d=x := by
  by_contra bad
  apply pos.ne'
  have expansion (i : I) : (coeff χ A i)^4 * χ i x =
      ∑ a ∈ A, ∑ b ∈ A, ∑ c ∈ A, ∑ d ∈ A, χ i (a+b+c+d) * χ i x := by
    rw [show (coeff χ A i)^4 = coeff χ A i * coeff χ A i * coeff χ A i * coeff χ A i by ring]
    simp only [coeff, additive, sum_mul, mul_sum]
    repeat' refine sum_congr rfl fun _ _ => ?_
    ring
  simp_rw [expansion]
  rw [sum_comm]
  refine sum_eq_zero fun a ha => ?_
  rw [sum_comm]
  refine sum_eq_zero fun b hb => ?_
  rw [sum_comm]
  refine sum_eq_zero fun c hc => ?_
  rw [sum_comm]
  refine sum_eq_zero fun d hd => ?_
  rw [orth, if_neg]
  exact fun h => bad ⟨a,ha,b,hb,c,hc,d,hd,h⟩

#print axioms parseval
#print axioms size
#print axioms positive
#print axioms four
end SpectrumCheck
