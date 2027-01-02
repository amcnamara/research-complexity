import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Deterministic exposure bound and the one-step probability estimate.
    All sums are over finite sets. No fixed transition kernel is assumed. -/
namespace MemberExposure
open Finset

variable {I J : Type*} [Fintype I] [Fintype J]

/-- A step may use any convex combination of the available templates.
    Each template has mass at most one after scaling by d, on each label.
    The upper bound on past exposure is needed only for positive weights. -/
theorem mixed (d a : ℝ) (q R : I → ℝ) (w : J → ℝ)
    (u : J → I → ℝ) (B : J → I → ℝ)
    (hr : ∀ i, 0 ≤ R i)
    (hw : ∀ j, 0 ≤ w j) (hs : ∑ j, w j = 1)
    (hq : ∀ i, q i = ∑ j, w j * u j i)
    (hb : ∀ j i, d * u j i ≤ B j i)
    (ha : ∀ j, 0 < w j → ∑ i, B j i * R i ≤ a) :
    d * (∑ i, q i * R i) ≤ a := by
  calc
    _ = ∑ j, w j * ∑ i, (d * u j i) * R i := by
      simp only [hq, mul_sum, sum_mul]
      rw [sum_comm]
      exact sum_congr rfl (fun _ _ => sum_congr rfl (fun _ _ => by ring))
    _ ≤ ∑ j, w j * a := by
      refine sum_le_sum (fun j _ => ?_)
      rcases (hw j).eq_or_lt with h | h
      · simp [← h]
      exact mul_le_mul_of_nonneg_left ((sum_le_sum (fun i _ =>
        mul_le_mul_of_nonneg_right (hb j i) (hr i))).trans (ha j h)) (hw j)
    _ = a := by rw [← sum_mul, hs, one_mul]

/-- Increment in squared cumulative exposure. -/
theorem increment (d a : ℝ) (q R : I → ℝ)
    (hn : ∀ i, 0 ≤ q i) (hs : ∑ i, q i = 1)
    (hc : ∀ i, d * q i ≤ 1) (ha : d * (∑ i, q i * R i) ≤ a) :
    d * (∑ i, (R i + q i)^2) ≤ d * (∑ i, (R i)^2) + (2*a+1) := by
  have h : d * (∑ i, q i ^ 2) ≤ 1 := by
    rw [mul_sum]
    refine le_trans (b := ∑ i, q i) ?_ hs.le
    exact sum_le_sum (fun i _ => by nlinarith [mul_le_mul_of_nonneg_right (hc i) (hn i)])
  have e : (∑ i, (R i + q i)^2) =
      (∑ i, R i ^ 2) + 2 * (∑ i, q i * R i) + ∑ i, q i ^ 2 := by
    rw [mul_sum, ← sum_add_distrib, ← sum_add_distrib]
    exact sum_congr rfl (fun _ _ => by ring)
  rw [e]
  linarith

/-- A path of T draws on k labels, using laws of point mass at most 1/d,
    cannot keep d times the current expected prior exposure below a. -/
theorem pathBound (d a : ℝ) (hd : 0 ≤ d) (T : ℕ)
    (q R : ℕ → I → ℝ) (hzero : ∀ i, R 0 i = 0)
    (hnext : ∀ t < T, ∀ i, R (t+1) i = R t i + q t i)
    (hn : ∀ t < T, ∀ i, 0 ≤ q t i) (hs : ∀ t < T, ∑ i, q t i = 1)
    (hc : ∀ t < T, ∀ i, d * q t i ≤ 1)
    (ha : ∀ t < T, d * (∑ i, q t i * R t i) ≤ a) :
    d * (T:ℝ)^2 ≤ Fintype.card I * ((T:ℝ)*(2*a+1)) := by
  have hist (t : ℕ) (ht : t ≤ T) :
      (∑ i, R t i) = t ∧ d * (∑ i, R t i ^ 2) ≤ (t:ℝ)*(2*a+1) := by
    induction t with
    | zero => simp [hzero]
    | succ t ih =>
      have h := Nat.lt_of_succ_le ht
      obtain ⟨h1, h2⟩ := ih h.le
      simp only [hnext t h, Nat.cast_succ]
      refine ⟨by rw [sum_add_distrib, h1, hs t h], ?_⟩
      exact (increment d a (q t) (R t) (hn t h) (hs t h) (hc t h) (ha t h)).trans
        (by linarith)
  obtain ⟨h1, h2⟩ := hist T le_rfl
  have cs : (T:ℝ)^2 ≤ (Fintype.card I:ℝ) * ∑ i, R T i ^ 2 := by
    have h := sum_mul_sq_le_sq_mul_sq (univ : Finset I) (fun _ => (1:ℝ)) (R T)
    simpa [h1] using h
  calc
    _ ≤ d * ((Fintype.card I:ℝ) * ∑ i, R T i ^ 2) := mul_le_mul_of_nonneg_left cs hd
    _ = (Fintype.card I:ℝ) * (d * ∑ i, R T i ^ 2) := by ring
    _ ≤ _ := mul_le_mul_of_nonneg_left h2 (Nat.cast_nonneg _)

/-- Before the first hit, a support with conditional hit probability b
    multiplies its expected surviving exponential weight by at most one. -/
theorem avoid (x b : ℝ) : (1-b) * Real.exp (x+b) ≤ Real.exp x := by
  have h : 1-b ≤ Real.exp (-b) := by linarith [Real.add_one_le_exp (-b)]
  calc
    _ ≤ Real.exp (-b) * Real.exp (x+b) :=
      mul_le_mul_of_nonneg_right h (Real.exp_pos _).le
    _ = _ := by rw [← Real.exp_add, show -b + (x+b) = x by ring]

#print axioms mixed
#print axioms increment
#print axioms pathBound
#print axioms avoid
end MemberExposure
