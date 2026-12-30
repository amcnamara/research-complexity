import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace NearMasks
open Finset

/-- A corrected price has no trade between its two summands. -/
theorem split (a h a₀ h₀ : ℝ) (ha : a₀ ≤ a) (hh : h₀ ≤ h) :
    a+h = a₀+h₀ ↔ a = a₀ ∧ h = h₀ := by
  constructor
  · intro e
    constructor <;> linarith
  · rintro ⟨rfl,rfl⟩
    rfl

/-- Earlier signed errors are multiplied by the nonnegative price
coefficients, regardless of the mask used at each position. -/
theorem loss {ι : Type*} (E : Finset ι) (f w : ι → ℝ) (η K : ℝ)
    (he : 0 ≤ η) (hw : ∀ i ∈ E, 0 ≤ w i)
    (hf : ∀ i ∈ E, -η ≤ f i) (cap : ∑ i ∈ E, w i ≤ K) :
    -(K*η) ≤ ∑ i ∈ E, w i*f i := by
  have h : ∑ i ∈ E, w i*(-η) ≤ ∑ i ∈ E, w i*f i :=
    sum_le_sum fun i hi => mul_le_mul_of_nonneg_left (hf i hi) (hw i hi)
  rw [← sum_mul] at h
  linarith only [h, mul_le_mul_of_nonneg_right cap he]

theorem large {ι : Type*} (E : Finset ι) (z : ι → ℝ) (t : ℝ)
    (lt : (E.card:ℝ)*t < 1) (hit : 1 ≤ ∑ i ∈ E, z i) :
    ∃ i ∈ E, t ≤ z i := by
  by_contra! bad
  have h : ∑ i ∈ E, z i ≤ ∑ _i ∈ E, t := sum_le_sum fun i hi => (bad i hi).le
  rw [sum_const, nsmul_eq_mul] at h
  exact (not_lt_of_ge (hit.trans h)) lt

/-- Round down a positive column reading onto a finite geometric grid.
The upper endpoint 1 is charged to the first band. -/
theorem band (s g : ℝ) (h : ℕ) (hs : 1 < s) (hh : 0 < h)
    (hg : g ≤ 1) (deep : 1 ≤ s^h*g) :
    ∃ i : ℕ, 1 ≤ i ∧ i ≤ h ∧ 1 ≤ s^i*g ∧ s^i*g ≤ s := by
  induction h with
  | zero => omega
  | succ n ih =>
    by_cases large : 1 ≤ s^n*g
    · by_cases hn : n = 0
      · subst n
        refine ⟨1, le_rfl, le_rfl, deep, ?_⟩
        rw [pow_one]
        exact mul_le_of_le_one_right (by linarith) hg
      · obtain ⟨i, hi, hin, hlo, hhi⟩ := ih (by omega) large
        exact ⟨i, hi, by omega, hlo, hhi⟩
    · refine ⟨n+1, by omega, le_rfl, deep, ?_⟩
      rw [pow_succ', mul_assoc]
      exact mul_le_of_le_one_right (by linarith) (not_le.mp large).le

/-- All atoms are needed for the global bound L on the multiplier.
The last two assertions cover the bit hit and forbid every bit miss. -/
theorem recover (s g f t L δ : ℝ) (h : ℕ)
    (hs : 1 < s) (hh : 0 < h) (hf : 0 ≤ f) (hL : f ≤ L)
    (hg : 0 ≤ g) (hg1 : g ≤ 1) (hit : t ≤ f*g)
    (l : 0 < L) (grid : L ≤ s^h*t) (sep : s*δ < t) :
    ∃ i : ℕ, 1 ≤ i ∧ i ≤ h ∧ 1 ≤ s^i*g ∧
      ∀ z : ℝ, f*z ≤ δ → s^i*z < 1 := by
  have pos : 0 < s := by linarith
  have dp : 1 ≤ s^h*g := by
    by_contra! bad
    have f1 := mul_le_mul_of_nonneg_right hL hg
    have f2 := mul_le_mul_of_nonneg_left (hit.trans f1) (pow_nonneg pos.le h)
    nlinarith only [grid, f2, mul_lt_mul_of_pos_left bad l]
  obtain ⟨i, hi, hin, hlo, hhi⟩ := band s g h hs hh hg1 dp
  refine ⟨i, hi, hin, hlo, fun z hz => ?_⟩
  by_contra! bad
  have h1 := mul_le_mul_of_nonneg_left bad hf
  have h2 := mul_le_mul_of_nonneg_right hhi (show 0 ≤ f*z from by
    have hz1 : 0 ≤ z := nonneg_of_mul_nonneg_right (by linarith : 0 ≤ s^i*z) (pow_pos pos i)
    exact mul_nonneg hf hz1)
  nlinarith only [mul_le_mul_of_nonneg_right h1 hg, h2,
    mul_le_mul_of_nonneg_left hz pos.le, sep, hit]

#print axioms split
#print axioms loss
#print axioms large
#print axioms band
#print axioms recover
end NearMasks
