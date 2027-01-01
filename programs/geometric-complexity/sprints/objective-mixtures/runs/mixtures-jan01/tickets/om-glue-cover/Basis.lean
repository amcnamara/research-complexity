import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace MixtureBasis

open Finset
noncomputable section

variable {I A S : Type*} [Fintype I] [Fintype A]

/-- State records a word of indices. The terminal weight of a label
    is one if some prefix identifies it up to the allowed ambiguity. -/
def total (step : S → I → S) (f : S → A → ℝ) : ℕ → S → A → ℝ
  | 0, s, x => f s x
  | k+1, s, x => ∑ i, total step f k (step s i) x

variable (step : S → I → S) (f : S → A → ℝ)

omit [Fintype A] in
theorem total_nonneg (hf : ∀ s x, 0 ≤ f s x) (k : ℕ) (s : S) (x : A) :
    0 ≤ total step f k s x := by
  induction k generalizing s with
  | zero => exact hf _ _
  | succ k ih => exact sum_nonneg (fun i _ => ih (step s i))

/-- One terminal bound, independent of how each label progressed. -/
theorem upper (C : ℝ) (hf : ∀ s, ∑ x, f s x ≤ C) (k : ℕ) (s : S) :
    ∑ x, total step f k s x ≤ (Fintype.card I : ℝ)^k * C := by
  induction k generalizing s with
  | zero => simpa only [total, pow_zero, one_mul] using hf s
  | succ k ih =>
    simp only [total]
    rw [sum_comm, pow_succ', mul_assoc]
    simpa only [sum_const, card_univ, nsmul_eq_mul] using
      sum_le_sum (s := (univ : Finset I)) (fun i _ => ih (step s i))

omit [Fintype A] in
/-- Each surviving label gets its own selection of improving indices.
    Already completed labels allow the entire next level. The potential
    decreases with remaining work, so a jump of several ranks is safe. -/
theorem lower (hf : ∀ s x, 0 ≤ f s x) (j : S → A → ℕ) (live : S → A → Prop)
    (w : ℕ → ℝ) (hw : Antitone w)
    (done : ∀ s x, live s x → j s x = 0 → w 0 ≤ f s x)
    (moves : ∀ s x, live s x → ∃ B : Finset I,
      (Fintype.card I : ℝ) * w (j s x) ≤ B.card * w (j s x - 1) ∧
      ∀ i ∈ B, live (step s i) x ∧ j (step s i) x ≤ j s x - 1)
    (k : ℕ) (s : S) (x : A) (h : live s x) (hk : j s x ≤ k) :
    (Fintype.card I : ℝ)^k * w (j s x) ≤ total step f k s x := by
  induction k generalizing s with
  | zero =>
    have hz : j s x = 0 := Nat.eq_zero_of_le_zero hk
    simpa only [total, hz, pow_zero, one_mul] using done s x h hz
  | succ k ih =>
    obtain ⟨B, hB, hb⟩ := moves s x h
    rw [pow_succ, mul_assoc, total]
    calc
      _ ≤ (Fintype.card I : ℝ)^k * (B.card * w (j s x - 1)) :=
        mul_le_mul_of_nonneg_left hB (by positivity)
      _ = ∑ _i ∈ B, (Fintype.card I : ℝ)^k * w (j s x - 1) := by
        rw [sum_const, nsmul_eq_mul, mul_left_comm]
      _ ≤ ∑ i ∈ B, total step f k (step s i) x := by
        apply sum_le_sum
        intro i hi
        obtain ⟨hi₁, hi₂⟩ := hb i hi
        exact (mul_le_mul_of_nonneg_left (hw hi₂) (by positivity)).trans
          (ih (step s i) hi₁ (by omega))
      _ ≤ _ := sum_le_sum_of_subset_of_nonneg (subset_univ B)
          (fun i _ _ => total_nonneg step f hf k (step s i) x)

/-- Enough columns refine the visible partition even after a loss D. -/
theorem refine (m r b D good : ℝ) (hr : 0 ≤ r) (hb : 0 ≤ b) (hm : 1 ≤ m) (hs : b ≤ m-r)
    (loss : 4 * D ≤ b * (m - 1))
    (dim : m*(m-1) - r*(r-1) ≤ 2*(D + good)) :
    (m-r)*(m-1) ≤ 4 * good := by
  nlinarith [mul_le_mul_of_nonneg_right hs (sub_nonneg.mpr hm),
    mul_nonneg hr (hb.trans hs)]


theorem count [Nonempty I] (k : ℕ) (s : S) (p C : ℝ)
    (cap : ∀ t, ∑ x, f t x ≤ C)
    (success : ∀ x, (Fintype.card I : ℝ)^k * p ≤ total step f k s x) :
    (Fintype.card A : ℝ) * p ≤ C := by
  have h := (sum_le_sum (s := (univ : Finset A)) (fun x _ => success x)).trans
    (upper step f C cap k s)
  rw [sum_const, nsmul_eq_mul, card_univ, mul_left_comm] at h
  have hp : 0 < (Fintype.card I : ℝ) := by exact_mod_cast Fintype.card_pos
  exact le_of_mul_le_mul_left h (pow_pos hp k)

#print axioms lower
#print axioms upper
#print axioms refine
#print axioms count
end
end MixtureBasis
