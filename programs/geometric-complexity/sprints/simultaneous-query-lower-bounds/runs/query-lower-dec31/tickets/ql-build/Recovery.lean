import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring

/- The common-list sums in signs.md and grid.md. All sums are finite and over ℝ. -/
namespace SignRecovery
open Finset
noncomputable section
variable {G I A Ω R K J L Y : Type} [Fintype G] [Fintype A] [Fintype I]
  [Fintype Ω] [Fintype R] [Fintype K] [Fintype L]

/-- Formula (5), with W extended by zero away from the chosen columns. -/
def table (T : I → A → Equiv.Perm G) (α : A → ℝ)
    (mask : Y → I → A → ℝ) (W : I → G → ℝ) (h : G) (y : Y) : ℝ :=
  ∑ i, ∑ a, α a * mask y i a * W i (T i a h)

/-- One address y h per h, even when all Fourier rows are requested.
    The first hypothesis is the signed tag rule, the second transports the
    character, and the third is (4). -/
theorem project (T : I → A → Equiv.Perm G) (α : A → ℝ)
    (mask : Y → I → A → ℝ) (W : I → G → ℝ) (y : G → Y)
    (x : I → ℝ) (τ ψ : G → ℝ) (phase : I → A → ℝ)
    (polar : ∀ h i a, τ h * mask (y h) i a = τ (T i a h) * x i)
    (translate : ∀ h i a, ψ h = ψ (T i a h) * phase i a)
    (layers : ∀ i, ∑ a, α a * phase i a = 1) :
    (∑ h, ψ h * (τ h * table T α mask W h (y h))) =
      ∑ s, ψ s * (τ s * ∑ i, x i * W i s) := by
  unfold table
  simp_rw [mul_sum]
  rw [sum_comm, sum_comm (f := fun s i => ψ s * (τ s * (x i * W i s)))]
  apply sum_congr rfl
  intro i _
  rw [sum_comm]
  calc
    _ = ∑ a, (α a * phase i a) * ∑ s, ψ s * (τ s * (x i * W i s)) := by
      apply sum_congr rfl
      intro a _
      rw [mul_sum, ← Equiv.sum_comp (T i a) (fun s => α a * phase i a * (ψ s * (τ s * (x i * W i s))))]
      apply sum_congr rfl
      intro h _
      calc
        _ = ψ h * (α a * (τ h * mask (y h) i a) * W i (T i a h)) := by ring
        _ = _ := by rw [translate h i a, polar h i a]; ring
    _ = _ := by rw [← sum_mul, layers, one_mul]

/-- Invert the minor only on the requested columns. The hypothesis on P
    is exactly the identity after the preceding sum and zero extension. -/
theorem untag [Fintype J] [DecidableEq J] (P : Ω → J → ℝ) (B : J → Ω → ℝ)
    (τ answer : J → ℝ) (rows : Ω → ℝ)
    (minor : ∀ j s, ∑ w, B j w * P w s = if j = s then 1 else 0)
    (sign : ∀ j, τ j * τ j = 1)
    (given : ∀ w, rows w = ∑ s, P w s * (τ s * answer s)) (j : J) :
    τ j * (∑ w, B j w * rows w) = answer j := by
  have pair : (∑ w, B j w * rows w) = τ j * answer j := by
    simp_rw [given, mul_sum, ← mul_assoc]
    rw [sum_comm]
    simp_rw [← sum_mul, minor]
    simp [ite_mul]
  rw [pair, ← mul_assoc, sign, one_mul]

/-- Equation (9) on one column of the inner block. The vectors supplied to
    the sign dictionaries may differ on every path and every row. -/
theorem tile [DecidableEq K] (U : R → K → I → ℝ) (x : R → I → ℝ)
    (D : L → R → K → ℝ) (v : L → K → ℝ) (h : L → (R → ℝ) → ℝ)
    (signed : ∀ (b : R → ℝ) (r : R) (k e : K), (∃ i, b = fun r => x r i) →
      ∑ l, h l b * D l r k * v l e = b r * (if k = e then 1 else 0))
    (e : K) :
    (∑ l, v l e * ∑ i, (∑ r, ∑ k, D l r k * U r k i) * h l (fun r => x r i)) =
    ∑ r, ∑ i, U r e i * x r i := by
  simp_rw [sum_mul, mul_sum]
  rw [sum_comm, sum_comm (f := fun r i => U r e i * x r i)]
  apply sum_congr rfl
  intro i _
  rw [sum_comm]
  apply sum_congr rfl
  intro r _
  rw [sum_comm]
  calc
    _ = ∑ k, U r k i * ∑ l, h l (fun r => x r i) * D l r k * v l e := by
      simp_rw [mul_sum]
      apply sum_congr rfl
      intro k _
      apply sum_congr rfl
      intro l _
      ring
    _ = _ := by simp [signed (fun r => x r i) r _ e ⟨i, rfl⟩, mul_ite]

#print axioms project
#print axioms untag
#print axioms tile
end
end SignRecovery
