import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Scalar consequences on a single cell. Use zero-based rounds and let
    v, z and r be evaluations on one fixed word, before division by L. -/
namespace SwitchLocal
open Finset

/-- Relative interior gives a segment with positive weight on any given
    point. Use this for either bit slack and for the norm guard. -/
theorem whole_cell {X : Type*} (f : X → ℝ) (p : X)
    (hn : ∀ x, 0 ≤ f x) (hp : f p = 0)
    (hseg : ∀ x, ∃ y t, (0 : ℝ) < t ∧ t ≤ 1 ∧
      f p = t * f x + (1-t) * f y) (x : X) : f x = 0 := by
  obtain ⟨y,t,ht,ho,h⟩ := hseg x
  by_contra ne
  have hx := (hn x).lt_of_ne (Ne.symm ne)
  linarith [mul_pos ht hx, mul_nonneg (sub_nonneg.mpr ho) (hn y)]

/-- At the interior reference price, a nonzero prefix stays positive.
    While it is zero, the corresponding residual evaluation is nonnegative. -/
theorem prefix_eval {m : ℕ} (v : ℕ → ℤ) (a r q z : ℕ → ℝ) (C H : ℝ)
    (ch : H + 1 ≤ C) (ch₀ : 0 ≤ C)
    (hr : 0 ≤ r 0) (hz : z 0 = 0)
    (hq : ∀ i < m, 1 ≤ q i)
    (ha : ∀ i < m, 0 < a i)
    (hb : ∀ i < m, -H * q i ≤ (v i : ℝ))
    (small : ∀ i < m, r (i+1) < a i)
    (res : ∀ i < m, r (i+1) = q i * r i - a i * (v i : ℝ))
    (step : ∀ i < m, z (i+1) = (v i : ℝ) + C * q i * z i) :
    (∀ i ≤ m, (z i = 0 ∧ 0 ≤ r i) ∨ 1 ≤ z i) ∧
    ∀ i < m, 0 < z i → 0 < z (i+1) := by
  have pos (i : ℕ) (hi : i < m) (h : 1 ≤ z i) : 1 ≤ z (i+1) := by
    have hqi := hq i hi
    have hq₀ : 0 ≤ q i := by linarith
    have hc := mul_le_mul_of_nonneg_right ch hq₀
    have hcz := mul_le_mul_of_nonneg_left h (mul_nonneg ch₀ hq₀)
    rw [step i hi]
    linarith [hb i hi]
  have inv (i : ℕ) (hi : i ≤ m) : (z i = 0 ∧ 0 ≤ r i) ∨ 1 ≤ z i := by
    induction i with
    | zero => exact Or.inl ⟨hz, hr⟩
    | succ i ih =>
      have lt : i < m := hi
      rcases ih lt.le with ⟨e, nn⟩ | h
      · have hqr := mul_nonneg (show 0 ≤ q i by linarith [hq i lt]) nn
        have hvi : (0 : ℤ) ≤ v i := by
          by_contra! hneg
          have hle : (v i : ℝ) ≤ -1 := by exact_mod_cast (show v i ≤ -1 by omega)
          have hmul := mul_le_mul_of_nonneg_left hle (ha i lt).le
          linarith [res i lt, small i lt]
        rcases hvi.eq_or_lt with h | h
        · left
          rw [step i lt, res i lt, e, ← h]
          simp [hqr]
        · have hvi' : (1 : ℝ) ≤ v i := by exact_mod_cast (show 1 ≤ v i by omega)
          right
          simpa [step i lt, e] using hvi'
      · exact Or.inr (pos i lt h)
  refine ⟨inv, ?_⟩
  intro i hi hip
  rcases inv i hi.le with ⟨h,_⟩ | h
  · linarith
  · linarith [pos i hi h]

/-- Each boundary row uses the same fixed prefix evaluations. Only r
    and a change with this row. The final residual is zero. -/
theorem expansion {m : ℕ} (v : ℕ → ℤ) (a r q z P : ℕ → ℝ) (C : ℝ)
    (hp : P 0 = 1) (hz : z 0 = 0) (end_r : r m = 0) (end_a : a m = 0)
    (prod : ∀ i < m, P (i+1) = P i * q i)
    (hp' : ∀ i ≤ m, 0 < P i) (hq : ∀ i < m, 0 < q i)
    (guard : ∀ i < m, C * a (i+1) ≤ a i)
    (res : ∀ i < m, r (i+1) = q i * r i - a i * (v i : ℝ))
    (step : ∀ i < m, z (i+1) = (v i : ℝ) + C * q i * z i) :
    (∀ i < m, 0 ≤ (a i - C * a (i+1)) / P (i+1)) ∧
    r 0 = ∑ i ∈ range m, (a i - C * a (i+1)) / P (i+1) * z (i+1) := by
  refine ⟨fun i hi => div_nonneg (sub_nonneg.mpr (guard i hi)) (hp' (i+1) hi).le, ?_⟩
  let potential := fun i => (r i + C * a i * z i) / P i
  have per (i : ℕ) (hi : i < m) :
      (a i - C * a (i+1)) / P (i+1) * z (i+1) =
        potential i - potential (i+1) := by
    dsimp [potential]
    rw [res i hi, step i hi, prod i hi]
    have hn := (hp' i hi.le).ne'
    have hqn := (hq i hi).ne'
    field_simp
    ring
  rw [sum_congr rfl (fun i hi => per i (mem_range.mp hi)), sum_range_sub']
  simp [potential, hp, hz, end_r, end_a]

#print axioms whole_cell
#print axioms prefix_eval
#print axioms expansion
end SwitchLocal
