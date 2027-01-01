import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- One pair of nonnegative terms shared between both halves of
   the parabola, and the obstruction on three consecutive bends.
   The account of cells, vertices and the induction are in cells.md. -/
namespace MixtureFold

def score (x j : ℝ) : ℝ := 2*x*j - j*j

theorem folded {L j y x a b : ℝ}
    (h : j = y ∨ j = L - y) (ab : a - b = 2*x-L) :
    score x j + a*(L-y-j) + b*(j-y) = score (x-a) y + a*L := by
  unfold score
  rcases h with rfl | rfl
  · ring
  · have eq : b = a - 2*x + L := by linarith
    rw [eq]
    ring

theorem signs {L j y a b : ℝ} (hy : y ≤ j) (hz : y ≤ L-j)
    (ha : 0 ≤ a) (hb : 0 ≤ b) :
    0 ≤ a*(L-y-j) ∧ 0 ≤ b*(j-y) :=
  ⟨mul_nonneg ha (by linarith), mul_nonneg hb (by linarith)⟩

theorem endpoints (x L y : ℝ) :
    score x (L-y) - score x y = (2*x-L)*(L-2*y) := by
  unfold score
  ring

/-- The height at a switch indexed by i is i*(i+1). -/
theorem crossing (i : ℝ) :
    score (i+1/2) i = i*(i+1) ∧ score (i+1/2) (i+1) = i*(i+1) := by
  unfold score
  constructor <;> ring

/-- A nonzero affine function of the price and support cannot
    vanish at three different switches. -/
theorem three {a b c i j k : ℝ} (hij : i ≠ j) (hjk : j ≠ k) (hik : i ≠ k)
    (hi : a+b*(i+1/2)+c*(i*(i+1)) = 0)
    (hj : a+b*(j+1/2)+c*(j*(j+1)) = 0)
    (hk : a+b*(k+1/2)+c*(k*(k+1)) = 0) :
    a = 0 ∧ b = 0 ∧ c = 0 := by
  have e₁ : (i-j)*(b+c*(i+j+1)) = 0 := by linarith
  have e₂ : (j-k)*(b+c*(j+k+1)) = 0 := by linarith
  have f₁ := (mul_eq_zero.mp e₁).resolve_left (sub_ne_zero.mpr hij)
  have f₂ := (mul_eq_zero.mp e₂).resolve_left (sub_ne_zero.mpr hjk)
  have e₃ : (i-k)*c = 0 := by linarith
  have hc := (mul_eq_zero.mp e₃).resolve_left (sub_ne_zero.mpr hik)
  rw [hc, zero_mul, add_zero] at f₁
  rw [hc, f₁, zero_mul, zero_mul, add_zero, add_zero] at hi
  exact ⟨hi, f₁, hc⟩

#print axioms folded
#print axioms signs
#print axioms endpoints
#print axioms crossing
#print axioms three
end MixtureFold
