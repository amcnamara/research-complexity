import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Scalar estimates for compression of a convex combination of slice means. -/
namespace HiddenSupport
open Finset

/-- Residual energy in a bin. Here v is variation and a is a bin mean. -/
theorem binEnergy (s : Finset ℕ) (x : ℕ → ℝ) (a v : ℝ)
    (h : ∀ i ∈ s, |x i - a| ≤ min 1 v) :
    ∑ i ∈ s, (x i - a)^2 ≤ (s.card : ℝ)*v := by
  rw [← nsmul_eq_mul, ← sum_const]
  refine sum_le_sum fun i hi => ?_
  obtain ⟨h1,h2⟩ := le_min_iff.mp (h i hi)
  rw [← sq_abs, pow_two]
  simpa only [one_mul] using mul_le_mul h1 h2 (abs_nonneg _) zero_le_one

/-- A movement in light coordinates has no dependence on the row count
apart from the cap. The heavier coordinates may have any common mass. -/
theorem movement (s : Finset ℕ) (x y : ℕ → ℝ) (cap : ℝ)
    (hc : 0 ≤ cap) (hx : ∀ i ∈ s, 0 ≤ x i) (hy : ∀ i ∈ s, 0 ≤ y i)
    (mx : ∑ i ∈ s, x i = 1) (my : ∑ i ∈ s, y i = 1)
    (fixed : ∀ i ∈ s, x i = y i ∨ (x i ≤ cap ∧ y i ≤ cap)) :
    ∑ i ∈ s, (x i - y i)^2 ≤ cap * 2 := by
  have aux : ∀ i ∈ s, (x i - y i)^2 ≤ cap * (x i + y i) := by
    intro i hi
    have a := hx i hi
    have b := hy i hi
    rcases fixed i hi with e|⟨u,w⟩
    · rw [e, sub_self, zero_pow (by decide : (2 : ℕ) ≠ 0)]
      exact mul_nonneg hc (add_nonneg b b)
    · nlinarith only [mul_le_mul_of_nonneg_left u a, mul_le_mul_of_nonneg_left w b,
        mul_nonneg a b]
  have total := sum_le_sum aux
  rw [← mul_sum, sum_add_distrib, mx, my, one_add_one_eq_two] at total
  exact total

/-- Bound the residual squared operator norm by charging k leading
squared singular values, each at least t, to the trace budget. -/
theorem spectralCharge (s : Finset ℕ) (e : ℕ → ℝ) (t B k n : ℝ)
    (ht : 0 ≤ t) (hn : 0 ≤ n) (hk : k = s.card)
    (hlarge : n ≤ 16*k) (hle : ∀ i ∈ s, t ≤ e i)
    (trace : k * (∑ i ∈ s, e i) ≤ 2*B*n) :
    t*n^2 ≤ 512*B*n := by
  have h := sum_le_sum hle
  rw [sum_const, nsmul_eq_mul, ← hk] at h
  have hpos : 0 ≤ k := by linarith
  have hsq := mul_self_le_mul_self hn hlarge
  nlinarith only [mul_le_mul_of_nonneg_left hsq ht, mul_le_mul_of_nonneg_left h hpos,
    trace]

/-- The sum of step costs telescopes down to the target support m,
including a last step that passes below m. Costs are divided by their
common numerator. -/
theorem costStep (m n j x y z E : ℝ)
    (hm : m*x = 1) (hn : n*y = 1) (hj : j*z = 1)
    (hy : 0 ≤ y) (hz : 0 ≤ z) (hx : 0 ≤ x)
    (hsmall : 4*j ≤ 3*n) (hstop : m ≤ n)
    (h : j ≤ m ∧ E = 0 ∨ m < j ∧ E ≤ 4*x-3*z) :
    y+E ≤ 4*x-3*y := by
  rcases h with ⟨_, he⟩|⟨_, he⟩
  · have h1 := mul_le_mul_of_nonneg_right hstop (mul_nonneg hx hy)
    have h2 : m*(x*y) = y := by rw [← mul_assoc, hm, one_mul]
    have h3 : n*(x*y) = x := by rw [mul_comm x y, ← mul_assoc, hn, one_mul]
    linarith only [h1,h2,h3,he]
  · have h1 := mul_le_mul_of_nonneg_right hsmall (mul_nonneg hy hz)
    have h2 : (4*j)*(y*z) = 4*y := by
      calc
        _ = 4*((j*z)*y) := by ring
        _ = _ := by rw [hj, one_mul]
    have h3 : (3*n)*(y*z) = 3*z := by rw [mul_assoc, ← mul_assoc n, hn, one_mul]
    linarith only [h1,h2,h3,he]

#print axioms binEnergy
#print axioms movement
#print axioms spectralCharge
#print axioms costStep
end HiddenSupport
