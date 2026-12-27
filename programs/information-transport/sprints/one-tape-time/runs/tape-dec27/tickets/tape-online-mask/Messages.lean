import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! A second moment estimate for prediction after a prefix message.
    The suffix query law is w and f contains the signed tests. Each
    message allows an arbitrary bounded response, including abstention. -/

namespace TapeMask
open Finset

variable {X Q I : Type} [Fintype Q]

noncomputable def contribution (S : Finset X) (w a : Q → ℝ) (f : Q → X → ℝ) : ℝ :=
  ∑ q, w q * (a q * ∑ x ∈ S, f q x)

private theorem fiber_bound (S : Finset X) (w a : Q → ℝ) (f : Q → X → ℝ)
    (hw : ∀ q, 0 ≤ w q) (mass : ∑ q, w q = 1) (ha : ∀ q, a q ^ 2 ≤ 1)
    (R : ℝ) (rows : ∀ x ∈ S, ∑ y ∈ S, ∑ q, w q * (f q x * f q y) ≤ R) :
    contribution S w a f ^ 2 ≤ (S.card:ℝ) * R := by
  let u : Q → ℝ := fun q ↦ ∑ x ∈ S, f q x
  have cs := sum_sq_le_sum_mul_sum_of_sq_eq_mul univ
    (r := fun q ↦ w q * (a q * u q)) (f := w)
    (g := fun q ↦ w q * (a q * u q)^2)
    (fun q _ ↦ hw q) (fun q _ ↦ mul_nonneg (hw q) (sq_nonneg _))
    (fun q _ ↦ by ring)
  rw [mass, one_mul] at cs
  apply cs.trans
  calc
    _ ≤ ∑ q, w q * (u q)^2 := by
      refine sum_le_sum fun q _ ↦ mul_le_mul_of_nonneg_left ?_ (hw q)
      rw [mul_pow]
      exact (mul_le_mul_of_nonneg_right (ha q) (sq_nonneg _)).trans_eq (one_mul _)
    _ = ∑ x ∈ S, ∑ y ∈ S, ∑ q, w q * (f q x * f q y) := by
      simp only [u, sq, sum_mul, mul_sum]
      rw [sum_comm]
      refine sum_congr rfl fun x _ ↦ ?_
      rw [sum_comm]
      exact sum_congr rfl fun y _ ↦ sum_congr rfl fun q _ ↦ by ring
    _ ≤ ∑ _x ∈ S, R := sum_le_sum rows
    _ = _ := by simp

theorem message_bound (s : Finset I) (parts : I → Finset X)
    (w : Q → ℝ) (answer : I → Q → ℝ) (f : Q → X → ℝ)
    (hw : ∀ q, 0 ≤ w q) (mass : ∑ q, w q = 1)
    (ha : ∀ i ∈ s, ∀ q, answer i q ^ 2 ≤ 1)
    (B L : ℝ) (hb : 0 ≤ B) (hl : 0 ≤ L)
    (rows : ∀ i ∈ s, ∀ x ∈ parts i,
      ∑ y ∈ parts i, ∑ q, w q * (f q x * f q y) ≤ B + L * (parts i).card) :
    (∑ i ∈ s, contribution (parts i) w (answer i) f)^2 ≤
      (∑ i ∈ s, ((parts i).card:ℝ)) *
      ((s.card:ℝ)*B + L * ∑ i ∈ s, ((parts i).card:ℝ)) := by
  let a : I → ℝ := fun i ↦ (parts i).card
  let b : I → ℝ := fun i ↦ B + L * a i
  have pa (i : I) : 0 ≤ a i := Nat.cast_nonneg _
  have pb (i : I) : 0 ≤ b i := add_nonneg hb (mul_nonneg hl (pa i))
  have step (i : I) (hi : i ∈ s) :
      |contribution (parts i) w (answer i) f| ≤ Real.sqrt (a i) * Real.sqrt (b i) := by
    rw [← Real.sqrt_mul (pa i)]
    apply Real.le_sqrt_of_sq_le
    rw [sq_abs]
    exact fiber_bound _ _ _ _ hw mass (ha i hi) _ (rows i hi)
  have h := (abs_sum_le_sum_abs _ s).trans ((sum_le_sum step).trans
    (Real.sum_sqrt_mul_sqrt_le s pa pb))
  have h' := pow_le_pow_left₀ (abs_nonneg _) h 2
  rw [sq_abs] at h'
  rw [mul_pow, Real.sq_sqrt (sum_nonneg fun i _ ↦ pa i),
    Real.sq_sqrt (sum_nonneg fun i _ ↦ pb i)] at h'
  simpa only [a, b, sum_add_distrib, ← mul_sum, sum_const, nsmul_eq_mul] using h'

#print axioms message_bound
end TapeMask
