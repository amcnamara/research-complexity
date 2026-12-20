import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace FixedPuriCheck

/-- Trial and optimal costs at two displaced endpoints.
    The penalty after averaging exceeds its central value. -/
theorem trial (x y p q u v a b gap curvature : ℝ)
    (hx : x + p ≤ u + gap) (hy : y + q ≤ v + gap)
    (he : u + v ≤ 2*(a + b + curvature)) (hp : 2*b ≤ p+q) :
    x + y ≤ 2*(a + curvature + gap) := by
  linarith only [hx, hy, he, hp]

/-- Direct simultaneous test of two paths. D is squared norm of
    the sum of the two amplitudes, D' includes all other paths. -/
theorem entry (D D' a b u z t : ℝ)
    (hp : D = a + b + 2*u) (h : |D'-(2+2*z)| ≤ t)
    (ha : |a-1| ≤ t) (hb : |b-1| ≤ t) (hr : |D-D'| ≤ 9*t) :
    |u-z| ≤ 6*t := by
  rw [abs_le] at h ha hb hr ⊢
  constructor <;> linarith

/-- A real L1-normalized left null vector is impossible for I+E. -/
theorem nonnull {n : ℕ} (E : Fin n → Fin n → ℝ) (c : Fin n → ℝ) (δ : ℝ)
    (herr : ∀ i j, |E i j| ≤ δ) (hδ : (n : ℝ) * δ < 1)
    (hc : ∑ i, |c i| = 1) (h : ∀ j, c j + ∑ i, c i * E i j = 0) : False := by
  have hcol (j : Fin n) : |c j| ≤ δ := by
    rw [eq_neg_of_add_eq_zero_left (h j), abs_neg]
    calc
      _ ≤ ∑ i, |c i * E i j| := Finset.abs_sum_le_sum_abs _ _
      _ ≤ ∑ i, |c i| * δ := Finset.sum_le_sum fun i _ => by
        rw [abs_mul]
        exact mul_le_mul_of_nonneg_left (herr i j) (abs_nonneg _)
      _ = δ := by rw [← Finset.sum_mul, hc, one_mul]
  have hs : ∑ j, |c j| ≤ ∑ _j : Fin n, δ := Finset.sum_le_sum (fun j _ => hcol j)
  simp only [hc, Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul] at hs
  exact (not_lt_of_ge hs) hδ

#print axioms trial
#print axioms entry
#print axioms nonnull
end FixedPuriCheck
