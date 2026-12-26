import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! The conditional variance charge in parallel.md (11) and the density change.
All probabilities are explicit finite sums. -/
namespace OddClusters
open Finset

variable {X : Type*}

def avg (S : Finset X) (p f : X → ℝ) : ℝ := ∑ x ∈ S, p x * f x

def loss (S : Finset X) (p f : X → ℝ) (c : ℝ) : ℝ :=
  ∑ x ∈ S, p x * (f x - c)^2

def varAtMean (S : Finset X) (p f : X → ℝ) : ℝ := loss S p f (avg S p f)

theorem best (S : Finset X) (p f : X → ℝ) (c : ℝ)
    (hn : ∑ x ∈ S, p x = 1) : varAtMean S p f ≤ loss S p f c := by
  let m := avg S p f
  have h : loss S p f c - loss S p f m = (m - c)^2 := by
    calc
      _ = ∑ x ∈ S, ((2 * (m - c)) * (p x * f x) + (c^2 - m^2) * p x) := by
        unfold loss
        rw [← sum_sub_distrib]
        apply sum_congr rfl
        intro x _
        ring
      _ = _ := by
        rw [sum_add_distrib, ← mul_sum, ← mul_sum, hn]
        change 2 * (m - c) * m + (c^2 - m^2) * 1 = _
        ring
  change loss S p f m ≤ _
  exact sub_nonneg.mp (h.symm ▸ sq_nonneg (m - c) : 0 ≤ loss S p f c - loss S p f m)

/-- H is the odd endpoint count, U the internal odd count, B flags two
odd endpoints in separate components, d the fixed total parity. -/
theorem endpoint (U H B d : ℕ) (hd : d ≤ 1) (hh : H ≤ 2)
    (hb : H = 2 → B = 1) (he : U = 0 → H % 2 = d) :
    ((H : ℝ) - d)^2 ≤ 4 * ((U : ℝ) + B) := by
  by_cases h : U + B = 0
  · have eq : H = d := by omega
    have hz : U = 0 ∧ B = 0 := by omega
    simp [eq, hz.1, hz.2]
  have hr : (1 : ℝ) ≤ U + (B : ℝ) := by
    exact_mod_cast (show 1 ≤ U + B by omega)
  have hl : (H : ℝ) ≤ 2 := by exact_mod_cast hh
  have hm : (d : ℝ) ≤ 1 := by exact_mod_cast hd
  have hu : 0 ≤ (H : ℝ) := Nat.cast_nonneg H
  have hv : 0 ≤ (d : ℝ) := Nat.cast_nonneg d
  nlinarith [mul_nonneg (show (0 : ℝ) ≤ 2 - (H - (d : ℝ)) by linarith)
    (show (0 : ℝ) ≤ 2 + (H - (d : ℝ)) by linarith)]

theorem bundle (S : Finset X) (p : X → ℝ) (U H B : X → ℕ) (d : ℕ)
    (hp : ∀ x ∈ S, 0 ≤ p x) (hn : ∑ x ∈ S, p x = 1)
    (hd : d ≤ 1) (hh : ∀ x ∈ S, H x ≤ 2)
    (hb : ∀ x ∈ S, H x = 2 → B x = 1)
    (he : ∀ x ∈ S, U x = 0 → H x % 2 = d)
    (hu : varAtMean S p (fun x => U x) ≤ 32 * avg S p (fun x => U x)) :
    varAtMean S p (fun x => (U x : ℝ) + H x) ≤
      72 * avg S p (fun x => U x) + 8 * avg S p (fun x => B x) := by
  let m := avg S p (fun x => U x)
  refine le_trans (best S p _ (m + d) hn) ?_
  calc
    _ ≤ 2 * varAtMean S p (fun x => U x) +
        (8 * avg S p (fun x => U x) + 8 * avg S p (fun x => B x)) := by
      change _ ≤ 2 * loss S p (fun x => U x) m + _
      unfold loss avg
      rw [mul_sum, mul_sum, mul_sum, ← sum_add_distrib, ← sum_add_distrib]
      apply sum_le_sum
      intro x hx
      have e := endpoint (U x) (H x) (B x) d hd (hh x hx) (hb x hx) (he x hx)
      have step : ((U x : ℝ) + H x - (m + d))^2 ≤
          2 * ((U x : ℝ) - m)^2 + 8 * ((U x : ℝ) + B x) := by
        nlinarith [sq_nonneg (((U x : ℝ) - m) - ((H x : ℝ) - d))]
      exact le_trans (mul_le_mul_of_nonneg_left step (hp x hx)) (le_of_eq (by ring))
    _ ≤ _ := by linarith

/-- Transfer the variance estimate with the ratio of largest to smallest
density, without division or any positivity assumption on individual atoms. -/
theorem reweight (S : Finset X) (p q f z : X → ℝ) (m k c : ℝ)
    (hn : ∑ x ∈ S, q x = 1)
    (hm : 0 ≤ m) (hc : 0 ≤ c) (hz : ∀ x ∈ S, 0 ≤ z x)
    (hi : ∀ x ∈ S, q x ≤ m * p x) (lo : ∀ x ∈ S, m * p x ≤ k * q x)
    (hv : varAtMean S p f ≤ c * avg S p z) :
    varAtMean S q f ≤ k * c * avg S q z := by
  refine le_trans (best S q f (avg S p f) hn) ?_
  calc
    _ ≤ m * varAtMean S p f := by
      unfold varAtMean loss
      rw [mul_sum]
      apply sum_le_sum
      intro x hx
      rw [← mul_assoc]
      exact mul_le_mul_of_nonneg_right (hi x hx) (sq_nonneg _)
    _ ≤ m * (c * avg S p z) := mul_le_mul_of_nonneg_left hv hm
    _ = c * (m * avg S p z) := by ring
    _ ≤ c * (k * avg S q z) := by
      apply mul_le_mul_of_nonneg_left _ hc
      unfold avg
      rw [mul_sum, mul_sum]
      apply sum_le_sum
      intro x hx
      rw [← mul_assoc, ← mul_assoc]
      exact mul_le_mul_of_nonneg_right (lo x hx) (hz x hx)
    _ = _ := by ring

#print axioms best
#print axioms endpoint
#print axioms bundle
#print axioms reweight
end OddClusters
