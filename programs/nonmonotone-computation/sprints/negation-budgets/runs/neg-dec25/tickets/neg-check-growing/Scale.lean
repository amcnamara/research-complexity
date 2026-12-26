import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.GCongr

/- Independent CHECK for neg-check-growing.
   X denotes log length, W its logarithm, B the branching factor.
   This file checks finite inequalities. It assumes the growth bounds supplied by
   rounding, the endpoint conditions and the inequalities on level costs. -/
namespace GrowingCheck
open Finset

/-- The cost of stepping to the next length absorbs the increase in W. -/
theorem step {x y w v r q f : ℝ} (hy : 0 ≤ y) (h : 0 < w + r)
    (hv : v ≤ w + r) (hs : y ≤ q * x * f * w / (w + r)) :
    y * v ≤ q * (x * w) * f := by
  calc
    y * v ≤ y * (w + r) := mul_le_mul_of_nonneg_left hv hy
    _ ≤ q * x * f * w := (le_div_iff₀ h).mp hs
    _ = q * (x * w) * f := by ring

/-- Varying factors may depend on all earlier lengths. -/
theorem transport (X W B : ℕ → ℝ) (θ q : ℝ)
    (hq : 0 ≤ q) (hx : ∀ i, 0 ≤ X i) (hw : ∀ i, 0 < W i) (hb : ∀ i, 0 < B i)
    (k : ℕ)
    (vw : ∀ i < k, W (i+1) ≤ W i + θ * Real.log (B i))
    (sx : ∀ i < k, X (i+1) ≤ q * X i * (B i) ^ θ * W i / (W i + θ * Real.log (B i))) :
    X k * W k ≤ q ^ k * (X 0 * W 0) * (∏ i ∈ range k, B i) ^ θ := by
  induction k with
  | zero => simp
  | succ k ih =>
    have hp : 0 ≤ ∏ i ∈ range k, B i :=
      prod_nonneg fun i _ => (hb i).le
    have hk := Nat.lt_succ_self k
    have hs := step (hx (k+1)) (lt_of_lt_of_le (hw _) (vw k hk)) (vw k hk) (sx k hk)
    have ht := ih (fun i hi => vw i (Nat.lt_succ_of_lt hi))
      (fun i hi => sx i (Nat.lt_succ_of_lt hi))
    rw [prod_range_succ, Real.mul_rpow hp (hb k).le, pow_succ]
    exact hs.trans ((mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left ht hq)
      (Real.rpow_nonneg (hb k).le θ)).trans_eq (by ring))

/-- A stopping length big enough compared with X 0 gives the cubic loss. -/
theorem terminal {x w x₀ w₀ q P : ℝ} {k : ℕ} (hw : 0 < w) (hw₀ : 0 < w₀)
    (hq : 0 ≤ q) (hp : 0 ≤ P) (stop : x₀ ≤ w * w₀ ^ 2)
    (transported : x * w ≤ q ^ k * (x₀ * w₀) * P) :
    x ≤ q ^ k * w₀ ^ 3 * P := by
  apply le_of_mul_le_mul_right _ hw
  calc
    x * w ≤ q ^ k * (x₀ * w₀) * P := transported
    _ ≤ q ^ k * (w * w₀ ^ 2 * w₀) * P := by gcongr
    _ = q ^ k * w₀ ^ 3 * P * w := by ring

/-- With a cheap starting level and an expensive last one, isolate adjacent levels.
    C can be the maximum of log(1 + monotone size) over the finite level. -/
theorem crossing (C X : ℕ → ℝ) (s : ℝ) (cheap : C 0 ≤ s * X 0)
    (k : ℕ) (dear : s * X k < C k) :
    ∃ i < k, C i ≤ s * X i ∧ s * X (i+1) < C (i+1) := by
  induction k with
  | zero => exact absurd cheap (not_le_of_gt dear)
  | succ k ih =>
    rcases le_or_gt (C k) (s * X k) with h | h
    · exact ⟨k, Nat.lt_succ_self k, h, dear⟩
    · obtain ⟨i, hi, ci⟩ := ih h
      exact ⟨i, Nat.lt_succ_of_lt hi, ci⟩

/-- Lower growth of W keeps the total number of weights small at the stop. -/
theorem width (W B : ℕ → ℝ) (θ : ℝ) (hb : ∀ i, 0 < B i) (k : ℕ)
    (grow : ∀ i < k, W i + θ * Real.log (B i) / 2 ≤ W (i+1)) :
    θ * Real.log (∏ i ∈ range k, B i) ≤ 2 * (W k - W 0) := by
  induction k with
  | zero => simp
  | succ k ih =>
    have hp : 0 < ∏ i ∈ range k, B i := prod_pos fun i _ => hb i
    rw [prod_range_succ, Real.log_mul hp.ne' (hb k).ne', mul_add]
    have h := ih (fun i hi => grow i (Nat.lt_succ_of_lt hi))
    linarith only [h, grow k (Nat.lt_succ_self k)]

/-- For our list length J and error cap E, t(J-2E) - QJ = 2tv > 0. -/
theorem strictMargin (Q v t J E : ℤ) (hq : 0 ≤ Q) (hv : 0 < v)
    (ht : t = 3 * Q + 1) (hj : J = 12 * t * v) (he : E = (4 * t + 1) * v) :
    Q * J < t * (J - 2 * E) := by
  have h : 0 < t := by omega
  have pos : 0 < 2 * t * v := mul_pos (mul_pos (by decide) h) hv
  have diff : t * (J - 2 * E) - Q * J = 2 * t * v := by rw [he, hj, ht]; ring
  exact sub_pos.mp (diff.symm ▸ pos : 0 < t * (J - 2 * E) - Q * J)

#print axioms step
#print axioms transport
#print axioms terminal
#print axioms crossing
#print axioms width
#print axioms strictMargin
end GrowingCheck
