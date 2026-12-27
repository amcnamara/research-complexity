import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Finite parts of the sign-score construction. -/
namespace LiftReweight
noncomputable section
open Finset
variable {X I : Type} [Fintype X] [Fintype I]

/-- An equal-weight sum of squares cannot be large everywhere unless
some member has large squared norm for the chosen distribution. -/
theorem obstruction (mass : X → ℝ) (square : I → X → ℝ)
    (u : I → ℝ) (A : ℝ)
    (h0 : ∀ x, 0 ≤ mass x) (h1 : ∑ x, mass x = 1)
    (bound : ∀ i, ∑ x, mass x * square i x ≤ A * u i)
    (point : ∀ x, A * (∑ i, u i) < ∑ i, square i x) : False := by
  have pos : ∃ x, 0 < mass x := by
    by_contra! hn
    have h := sum_nonpos (s := (univ : Finset X)) (fun x _ => hn x)
    linarith
  obtain ⟨x, hx⟩ := pos
  have strict : ∑ z, mass z * (A * ∑ i, u i) <
      ∑ z, mass z * (∑ i, square i z) := by
    refine sum_lt_sum (fun z _ => mul_le_mul_of_nonneg_left (point z).le (h0 z))
      ⟨x, mem_univ x, mul_lt_mul_of_pos_left (point x) hx⟩
  rw [← sum_mul, h1, one_mul] at strict
  simp_rw [mul_sum] at strict
  rw [sum_comm (f := fun z i => mass z * square i z)] at strict
  exact (not_le_of_gt strict) (sum_le_sum fun i _ => bound i)

/-- Conditional pointwise score variance under one sign tilt.
The hypotheses follow by oddness and orthogonal projection. -/
theorem tilt (prob p : X → ℝ) (V : ℝ)
    (total : ∑ x, prob x = 1)
    (mean : ∑ x, prob x * p x = V)
    (second : ∑ x, prob x * (p x)^2 = V) :
    ∑ x, prob x * (p x - 1)^2 = 1 - V := by
  have eqn (x : X) : prob x * (p x - 1)^2 =
      prob x * (p x)^2 - 2 * (prob x * p x) + prob x := by ring
  simp_rw [eqn, sum_add_distrib, sum_sub_distrib, ← mul_sum]
  rw [total, mean, second]
  ring

/-- A random list misses a threshold only where each individual
summand also misses it. The weights need not be independent. -/
theorem bad (weight score : I → ℝ) (h : ∀ i, 0 ≤ weight i) (t : ℝ) :
    (if ∀ i, score i < t then ∑ i, weight i else 0) ≤
      ∑ i, if score i < t then weight i else 0 := by
  split
  next hp => simp [hp]
  next => exact sum_nonneg fun i _ => by split <;> simp [h]

/-- Pointwise loss after random multiplication by a sign character.
The trimmed values y already include the undoing sign. -/
theorem homogeneous (p y : I → ℝ) (q f : ℝ) (hp : ∀ i, 0 ≤ p i)
    (norm : ∑ i, p i = 1) (mean : ∑ i, p i * y i = q * f) :
    (q*f)^2 ≤ ∑ i, p i * (y i)^2 := by
  have h : 0 ≤ ∑ i, p i * (y i - q*f)^2 :=
    sum_nonneg fun i _ => mul_nonneg (hp i) (sq_nonneg _)
  have eqn (i : I) : p i * (y i - q*f)^2 =
      p i * (y i)^2 - (2*q*f)*(p i * y i) + p i * (q*f)^2 := by ring
  simp_rw [eqn, sum_add_distrib, sum_sub_distrib, ← mul_sum, ← sum_mul] at h
  rw [norm, mean] at h
  linarith

#print axioms obstruction
#print axioms tilt
#print axioms bad
#print axioms homogeneous
end
end LiftReweight

namespace LiftReweight

/-- A prefix producing the desired character degree occurs in a window
of length 2*j+1. Use s k = card (S ∆ T_k) where T_k is a k-prefix. -/
theorem prefix_hit (s : ℕ → ℕ) (N j d : ℕ)
    (lo : j ≤ d) (hi : d + j ≤ N)
    (start : s 0 = j) (last : s N = N - j)
    (step : ∀ k < N, s (k+1) ≤ s k + 1)
    (small : ∀ k ≤ N, s k ≤ j + k)
    (large : ∀ k ≤ N, k ≤ s k + j) :
    ∃ k ≤ N, d - j ≤ k ∧ k ≤ d + j ∧ s k = d := by
  have walk (n : ℕ) (hn : n ≤ N) (ge : d ≤ s n) :
      ∃ k ≤ n, s k = d := by
    induction n with
    | zero => exact ⟨0, le_rfl, by omega⟩
    | succ n ih =>
      by_cases h : d ≤ s n
      · obtain ⟨k, hk, he⟩ := ih (by omega) h
        exact ⟨k, by omega, he⟩
      · have h' := step n (by omega)
        exact ⟨n+1, le_rfl, by omega⟩
  obtain ⟨k, hk, he⟩ := walk N le_rfl (by omega)
  have h₁ := small k hk
  have h₂ := large k hk
  exact ⟨k, hk, by omega, by omega, he⟩

#print axioms prefix_hit
end LiftReweight
