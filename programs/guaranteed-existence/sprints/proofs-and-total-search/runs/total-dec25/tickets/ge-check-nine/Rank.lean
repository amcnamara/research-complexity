import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic

/-! Signed combinations of uniform fixed-size laws. The triangular argument
determines weights from their falling moments, with no positivity assumption. -/

namespace RankCheck
open Finset

noncomputable def ff (x : ℝ) : ℕ → ℝ
  | 0 => 1
  | s+1 => ff x s * (x-s)

theorem ff_pos {x : ℝ} {s : ℕ} (h : (s : ℝ) ≤ x) : 0 < ff x s := by
  induction s with
  | zero => simp [ff]
  | succ s ih =>
    rw [ff]
    push_cast at h
    exact mul_pos (ih (by linarith)) (by linarith)

theorem ff_zero {t s : ℕ} (h : t < s) : ff t s = 0 := by
  induction s with
  | zero => omega
  | succ s ih =>
    rw [ff]
    rcases Nat.lt_or_eq_of_le (Nat.le_of_lt_succ h) with hl|rfl
    · rw [ih hl, zero_mul]
    · ring

noncomputable def moment (d : ℕ) (w : ℕ → ℝ) (s : ℕ) :=
  ∑ t ∈ range (d+1), w t * ff t s

/-- Peel off the top value. All smaller ranks vanish on the top basis vector. -/
theorem realize (d : ℕ) (u : ℕ → ℝ) :
    ∃ w : ℕ → ℝ, ∀ s ≤ d, moment d w s = u s := by
  induction d generalizing u with
  | zero =>
    exact ⟨fun _ => u 0, fun s hs => by
      have : s = 0 := by omega
      simp [this, moment, ff]⟩
  | succ d ih =>
    let k := d+1
    let c := u k / ff k k
    obtain ⟨v, hv⟩ := ih (fun s => u s - c * ff k s)
    refine ⟨fun t => if t = k then c else v t, fun s hs => ?_⟩
    have splitSum : moment k (fun t => if t = k then c else v t) s =
        moment d v s + c * ff k s := by
      unfold moment
      rw [sum_range_succ]
      simp only [if_true]
      congr 1
      exact sum_congr rfl (fun t ht => by rw [if_neg (ne_of_lt (show t < k from mem_range.mp ht))])
    rw [splitSum]
    rcases Nat.lt_or_eq_of_le hs with h|h
    · rw [hv s (by omega)]
      ring
    · have he : s = k := h
      rw [he]
      have vz : moment d v k = 0 := by
        apply sum_eq_zero
        exact fun t ht => by rw [ff_zero (show t < k from mem_range.mp ht), mul_zero]
      rw [vz, zero_add]
      exact div_mul_cancel₀ _ (ff_pos le_rfl).ne'

/-- An affine factor can be included before the last interpolation step. -/
theorem affine (d s : ℕ) (w : ℕ → ℝ) (u v : ℝ) :
    (∑ t ∈ range (d+1), w t * ff t s * (u + v * t)) =
      (u + v * s) * moment d w s + v * moment d w (s+1) := by
  unfold moment
  rw [mul_sum, mul_sum, ← sum_add_distrib]
  refine sum_congr rfl fun t _ => ?_
  rw [ff]
  ring

/-- The factor u+v*t counts ports rather than distinct variables.
The moment ff z s may be zero and z may lie outside the slice interval. -/
theorem activity {m s : ℕ} (z u v : ℝ) (w : ℕ → ℝ)
    (hw : ∀ j ≤ m, moment m w j = ff z j) (hs : s < m) :
    (∑ t ∈ range (m+1), w t * ff t s / ff m s * (u + v * t)) =
      ff z s / ff m s * (u + v * z) := by
  simp_rw [div_mul_eq_mul_div]
  rw [← sum_div, affine, hw s hs.le, hw (s+1) hs, ff]
  ring

noncomputable def target (a b : ℕ) (H : ℝ) (s : ℕ) :=
  ff a s * ff b s / ff H s

/-- Fix s edges and mark an unused port on the a-side. The factor
(a-t)/(a-s) is the chance this port is unmatched at rank t, conditional
on the s required edges. The b-side can be exhausted. -/
theorem unmatched {a b q s : ℕ} (H : ℝ) (w : ℕ → ℝ)
    (ha : s < a) (hb : s ≤ b) (hq : s ≤ q) (hh : (s : ℝ) < H)
    (hw : ∀ j ≤ min (min a b) (q+1),
      moment (min (min a b) (q+1)) w j = target a b H j) :
    (∑ t ∈ range (min (min a b) (q+1)+1),
      w t * ff t s / (ff a s * ff b s) * (((a : ℝ)-t) / (a-s))) =
      (H-b) / (ff H s * (H-s)) := by
  let d := min (min a b) (q+1)
  have h0 : moment d w s = target a b H s := hw _ (by omega)
  have h1 : moment d w (s+1) = target a b H (s+1) := by
    rcases lt_or_eq_of_le hb with h|h
    · exact hw _ (by omega)
    · have hzero : moment d w (s+1) = 0 := by
        apply sum_eq_zero
        intro t ht
        have ht' := mem_range.mp ht
        rw [ff_zero (show t < s+1 by omega), mul_zero]
      rw [hzero, target, ff_zero (show b < s+1 by omega)]
      simp
  have ha' : (s : ℝ) < a := by exact_mod_cast ha
  have hb' : (s : ℝ) ≤ b := by exact_mod_cast hb
  have fa := (ff_pos ha'.le).ne'
  have fb := (ff_pos hb').ne'
  have fh := (ff_pos hh.le).ne'
  have va := (sub_pos.mpr ha').ne'
  have vh := (sub_pos.mpr hh).ne'
  calc
    _ = (∑ t ∈ range (d+1), w t * ff t s * ((a : ℝ) + (-1) * t)) /
          (ff a s * ff b s * (a-s)) := by
        rw [sum_div]
        refine sum_congr rfl fun t _ => ?_
        rw [div_mul_div_comm]
        ring
    _ = _ := by
      rw [affine, h0, h1]
      simp only [target, ff]
      field_simp
      ring

#print axioms realize
#print axioms affine
#print axioms activity
#print axioms unmatched

end RankCheck
