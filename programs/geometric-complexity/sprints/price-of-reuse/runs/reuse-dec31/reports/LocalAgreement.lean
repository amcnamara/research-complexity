import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Data.Real.Basic

open Finset
namespace LocalAgreement

/-- Equality with a previous combination need hold only on this test's support. -/
theorem restricted {α : Type} (J : Finset α) (z w t : α → ℝ)
    (same : ∀ i ∈ J, z i = w i) (kill : ∑ i ∈ J, t i * w i = 0) :
    ∑ i ∈ J, t i * z i = 0 := by
  rw [← kill]
  exact sum_congr rfl (fun i hi => by rw [same i hi])

theorem slice (x y v : ℝ) (hv : v = 0 ∨ v = 1) :
    (1-2*v) * (v + x - 2*v*x) * y = (x-v)*y := by
  rcases hv with h|h <;> rw [h] <;> ring

theorem sameCoordinate (x y a b : ℝ) :
    ((x-a)*y) - ((x-b)*y) = (b-a)*y := by ring

theorem innovations {ι : Type} (F : Finset ι) (c n : ι → ℝ) (p b : ℝ)
    (hp : 0 ≤ p) (cap : ∑ i ∈ F, n i ≤ b)
    (step : ∀ i ∈ F, c i ≤ 1 + p * n i) :
    ∑ i ∈ F, c i ≤ (F.card : ℝ) + p * b := by
  have h := sum_le_sum step
  rw [sum_add_distrib, sum_const, nsmul_eq_mul, mul_one, ← mul_sum] at h
  exact h.trans (add_le_add_left (mul_le_mul_of_nonneg_left cap hp) _)

theorem manyBad (s d t k : ℕ) (hs : 0 < s) (hk : 2*k ≤ s)
    (loss : t*(s+1-k) ≤ s*d) : t ≤ 2*d := by
  by_contra! h
  have h₁ : s ≤ 2*(s+1-k) := by omega
  have h₂ := Nat.mul_le_mul_left t h₁
  have h₃ := Nat.mul_lt_mul_of_pos_right h hs
  nlinarith

theorem scale (d t w b q p : ℝ)
    (hb : 0 ≤ b) (hp : 0 ≤ p) (bill : w ≤ b)
    (bound : t*q*d^2 ≤ t*d^3 + p*b*w) :
    t*d^2*(q-d) ≤ p*b^2 := by
  have := mul_le_mul_of_nonneg_left bill (mul_nonneg hp hb)
  nlinarith

/-- Agreement on pivot coordinates and one additional coordinate at a
time gives one common witness if the pivot restriction is injective. -/
theorem pivots {ι : Type} (W : Set (ι → ℝ)) (L P : Set ι) (z y : ι → ℝ)
    (hy : y ∈ W) (fit : ∀ i ∈ P, y i = z i)
    (localFit : ∀ i ∈ L, ∃ w ∈ W, w i = z i ∧ ∀ j ∈ P, w j = z j)
    (determined : ∀ a ∈ W, ∀ b ∈ W, (∀ i ∈ P, a i = b i) → ∀ i ∈ L, a i = b i) :
    ∀ i ∈ L, y i = z i := by
  intro i hi
  obtain ⟨w, hw, wi, hP⟩ := localFit i hi
  have eq := determined y hy w hw (fun j hj => (fit j hj).trans (hP j hj).symm) i hi
  exact eq.trans wi

#print axioms pivots
#print axioms restricted
#print axioms slice
#print axioms sameCoordinate
#print axioms innovations
#print axioms manyBad
#print axioms scale
end LocalAgreement
