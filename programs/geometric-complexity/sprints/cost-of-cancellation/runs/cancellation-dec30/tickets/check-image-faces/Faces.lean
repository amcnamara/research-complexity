import Mathlib.Data.Nat.Choose.Vandermonde
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/- Exact scalar part of (i) from primal and polar incidence bounds.
   r = k - 1. Geometric input is isolated in the hypotheses. -/
open Finset
namespace ImageFaces
noncomputable section

def harmonic (k : ℕ) : ℝ := ∑ i ∈ range k, 1 / ((i : ℝ) + 1)

def weight (r i : ℕ) : ℝ := 1 / (((i : ℝ) + 1) * (((r - i : ℕ) : ℝ) + 1))

private theorem split_weight {x y z : ℝ} (hx : 0 < x) (hy : 0 < y) (hz : z = x+y) :
    1 / (x*y) = (1/x + 1/y) / z := by
  rw [hz]
  field_simp
  exact add_comm x y

theorem weight_sum (r : ℕ) :
    ∑ i ∈ range (r+1), weight r i = 2 * harmonic (r+1) / ((r : ℝ) + 2) := by
  let g := fun i : ℕ => 1 / ((i : ℝ) + 1)
  have hr : ∑ i ∈ range (r+1), g (r-i) = ∑ i ∈ range (r+1), g i := by
    simpa using sum_range_reflect g (r+1)
  calc
    _ = ∑ i ∈ range (r+1), (g i + g (r-i)) / ((r : ℝ) + 2) := by
      refine sum_congr rfl fun i hi => ?_
      have hir : i ≤ r := Nat.le_of_lt_succ (mem_range.mp hi)
      have hadd : (r : ℝ) = (i : ℝ) + ((r-i : ℕ) : ℝ) := by
        rw [Nat.cast_sub hir]; ring
      unfold weight
      dsimp [g]
      exact split_weight (by positivity) (by positivity) (by linarith)
    _ = _ := by
      simp_rw [div_eq_mul_inv, ← sum_mul, sum_add_distrib, hr, ← two_mul]
      rfl

theorem harmonic_factor_le_one (r : ℕ) :
    2 * harmonic (r+1) / ((r : ℝ) + 2) ≤ 1 := by
  have hb : ∑ i ∈ range r, 1 / (((i + 1 : ℕ) : ℝ) + 1) ≤ (r : ℝ) * (1/2) := by
    calc
      _ ≤ ∑ _i ∈ range r, (1 : ℝ) / 2 := by
        refine sum_le_sum fun i _ => ?_
        apply one_div_le_one_div_of_le (by norm_num)
        push_cast
        linarith [(Nat.cast_nonneg (α := ℝ) i)]
      _ = _ := by simp
  unfold harmonic
  rw [sum_range_succ', div_le_iff₀ (by positivity : (0 : ℝ) < r + 2)]
  rw [Nat.cast_zero, zero_add, div_one]
  linarith

theorem paired_faces {r s d h : ℕ} {A B : ℝ} (balance : d + h = s + r)
    (f : ℕ → ℝ) (hf : ∀ i ≤ r, 0 ≤ f i)
    (primal : ∀ i ≤ r, f i * (i + 1 : ℝ) ≤ A * d.choose i)
    (polar : ∀ i ≤ r, f i * (((r-i : ℕ) : ℝ) + 1) ≤ B * h.choose (r-i)) :
    (∑ i ∈ range (r+1), f i) ^ 2 ≤
      A * B * (s+r).choose r * (2 * harmonic (r+1) / ((r : ℝ) + 2)) := by
  have hw : ∀ i ∈ range (r+1), 0 < weight r i := by
    intro i _
    unfold weight
    positivity
  have hv : ((s+r).choose r : ℝ) =
      ∑ i ∈ range (r+1), (d.choose i : ℝ) * h.choose (r-i) := by
    rw [← balance, Nat.add_choose_eq, Nat.cast_sum]
    simp_rw [Nat.cast_mul]
    exact Finset.Nat.sum_antidiagonal_eq_sum_range_succ
      (fun i z => (d.choose i : ℝ) * h.choose z) r
  rw [← weight_sum]
  apply (div_le_iff₀ (sum_pos hw (nonempty_range_iff.mpr (by omega)))).mp
  refine (sq_sum_div_le_sum_sq_div _ f hw).trans ?_
  rw [hv, mul_sum]
  refine sum_le_sum fun i hi => ?_
  have hir := Nat.le_of_lt_succ (mem_range.mp hi)
  have hp := hf i hir
  have hm := mul_le_mul (primal i hir) (polar i hir)
    (by positivity) ((show 0 ≤ f i * (i + 1 : ℝ) by positivity).trans (primal i hir))
  rw [weight, one_div, div_inv_eq_mul, sq, mul_mul_mul_comm (f i) (f i),
    mul_mul_mul_comm A B]
  exact hm

#print axioms paired_faces
#print axioms harmonic_factor_le_one

end
end ImageFaces
