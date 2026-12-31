import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Arithmetic of the sign coupling and the stopping rule. -/
namespace SignCompletion
open Finset

/-- Any two mild signs keep the probability of unanimity below one half. -/
theorem unanimous {p q r : ℝ} (p1 : p ≤ 1) (q0 : 0 ≤ q)
    (q1 : q ≤ 2/3) (r0 : 0 ≤ r) (r1 : r ≤ 2/3) : p*q*r ≤ 4/9 := by
  have a : p*q ≤ 2/3 := (mul_le_of_le_one_left q0 p1).trans q1
  have b : p*q*r ≤ 2/3 * (2/3) :=
    mul_le_mul a r1 r0 (by norm_num)
  linarith

/-- f = probability that a uniform member of the triple has the favored
    sign, a = probability all three do, q = old chance on a mixed triple.
    Scaling all mixed chances produces a fair sign. -/
theorem rebalance (f a : ℝ) (hf : 1/2 ≤ f) (ha : a ≤ 4/9) :
    ∃ t : ℝ, 0 ≤ t ∧ t ≤ 1 ∧ a + (f-a)*t = 1/2 ∧
      ∀ q : ℝ, 0 ≤ q → q ≤ 1 →
        0 ≤ q*t ∧ q*t ≤ 1 ∧ (q-q*t)^2 ≤ 324*(f-1/2)^2 := by
  have h : 0 < f-a := by linarith
  let t := (1/2-a)/(f-a)
  have h0 : 0 ≤ t := div_nonneg (by linarith) h.le
  have h1 : t ≤ 1 := (div_le_iff₀ h).mpr (by linarith)
  have he : (f-a)*t = 1/2-a := mul_div_cancel₀ _ h.ne'
  refine ⟨t, h0, h1, by linarith, ?_⟩
  intro q q0 q1
  have hq : q*t ≤ q := mul_le_of_le_one_right q0 h1
  have h2 : q-q*t ≤ 1-t := by nlinarith
  have h3 : 1-t ≤ 18*(f-1/2) := by
    have h4 := mul_nonneg (show 0 ≤ f-a-1/18 by linarith) (sub_nonneg.mpr h1)
    nlinarith
  refine ⟨mul_nonneg q0 h0, hq.trans q1, ?_⟩
  have h5 := mul_self_le_mul_self (sub_nonneg.mpr hq) (h2.trans h3)
  nlinarith

/-- For a partition into stopped prefixes, w is the unconditioned
    probability of a prefix and v its remaining success probability.
    The successful prefixes alone carry the mass p. -/
theorem prefixMass {I : Type*} (s : Finset I) (w v : I → ℝ)
    (p K : ℝ) (hp : 0 < p) (K0 : 0 < K)
    (hn : ∀ i ∈ s, 0 ≤ w i) (hv : ∀ i ∈ s, v i ≤ K*p)
    (hs : ∑ i ∈ s, w i * v i = p) : 1/K ≤ ∑ i ∈ s, w i := by
  have h := sum_le_sum (s := s) fun i hi =>
    mul_le_mul_of_nonneg_left (hv i hi) (hn i hi)
  rw [hs, ← sum_mul] at h
  apply (div_le_iff₀ K0).mpr
  apply le_of_mul_le_mul_right _ hp
  rw [one_mul, mul_assoc]
  exact h

/-- A sequence of nonterminal jumps multiplies the success probability.
    The final interval can then be paid for once. -/
theorem jumps (p : ℕ → ℝ) (R : ℝ) (hr : 0 ≤ R) (n : ℕ)
    (h : ∀ i < n, R*p i ≤ p (i+1)) (hend : p n ≤ 1) :
    R^n * p 0 ≤ 1 := by
  suffices ∀ i ≤ n, R^i * p 0 ≤ p i from (this n le_rfl).trans hend
  intro i
  induction i with
  | zero => simp
  | succ i ih =>
    intro hi
    rw [pow_succ', mul_assoc]
    exact (mul_le_mul_of_nonneg_left (ih (Nat.le_of_succ_le hi)) hr).trans (h i hi)

#print axioms unanimous
#print axioms rebalance
#print axioms prefixMass
#print axioms jumps
end SignCompletion
