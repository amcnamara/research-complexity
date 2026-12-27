import Mathlib.Analysis.Convex.SpecificFunctions.Basic
import Mathlib.Analysis.Convex.Jensen
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

/-!
Independent finite check of the thinning in unary.md. Fix the raw input
and the term labels first. J indexes medium factors, Ω the auxiliary
draw, and a j is the fraction of one role's bits in factor j.
-/

namespace DepthFiveCheck
open Finset

variable {J Ω : Type} [Fintype J] [Fintype Ω]

structure Draw (J Ω : Type) [Fintype Ω] where
  w : Ω → ℝ
  keep : J → Ω → ℝ
  nonneg : ∀ x, 0 ≤ w x
  prob : ∑ x, w x = 1
  lo : ∀ j x, 0 ≤ keep j x
  hi : ∀ j x, keep j x ≤ 1
  marginal : ∀ i, ∑ x, w x * keep i x = 1/32
  pair : ∀ i j, i ≠ j → ∑ x, w x * keep i x * keep j x ≤ 1/1024

noncomputable def saved (d : Draw J Ω) (a : J → ℝ) (i : J) (x : Ω) : ℝ :=
  if (∑ j, a j * d.keep j x) ≤ 1/8 then d.keep i x else 0

/-- The extra exposed load is charged only to pairs of distinct factors. -/
theorem light_hit (d : Draw J Ω) (a : J → ℝ) (i : J)
    (ha : ∀ j, 0 ≤ a j) (budget : ∑ j, a j ≤ 1) (light : a i ≤ 1/16) :
    1/64 ≤ ∑ x, d.w x * saved d a i x := by
  classical
  let rest (x : Ω) := ∑ j ∈ univ.erase i, a j * d.keep j x
  have pay : ∑ x, d.w x * d.keep i x * rest x ≤ 1/1024 := by
    dsimp [rest]
    simp_rw [mul_sum]
    rw [sum_comm]
    calc
      _ ≤ ∑ j ∈ univ.erase i, a j * (1/1024) := by
        refine sum_le_sum fun j hj => ?_
        have ne : i ≠ j := (mem_erase.mp hj).1.symm
        apply le_trans _ (mul_le_mul_of_nonneg_left (d.pair i j ne) (ha j))
        rw [mul_sum]
        exact le_of_eq (sum_congr rfl fun x _ => by ring)
      _ ≤ 1/1024 := by
        rw [← sum_mul]
        have sub := sum_le_sum_of_subset_of_nonneg (erase_subset i (univ : Finset J))
          (fun j _ _ => ha j)
        linarith
  have point (x : Ω) : d.w x * d.keep i x ≤ d.w x * saved d a i x +
      16 * (d.w x * d.keep i x * rest x) := by
    have pos := mul_nonneg (d.nonneg x) (d.lo i x)
    unfold saved
    split
    · have h : 0 ≤ rest x := sum_nonneg fun j _ => mul_nonneg (ha j) (d.lo j x)
      linarith [mul_nonneg pos h]
    · rename_i bad
      have eq : rest x + a i * d.keep i x = ∑ j, a j * d.keep j x :=
        sum_erase_add _ _ (mem_univ i)
      have h : 1/16 ≤ rest x := by
        linarith [(mul_le_of_le_one_right (ha i) (d.hi i x))]
      linarith [mul_le_mul_of_nonneg_left h pos]
  have total := sum_le_sum (s := univ) fun x _ => point x
  rw [d.marginal, sum_add_distrib, ← mul_sum] at total
  linarith

/-- E indexes hits after the raw words and labels have been fixed. All
hits see the same draw. Here exp (3 log 2 X) is the moment 8^X. -/
theorem thin_moment {E : Type} [Fintype E] (d : Draw J Ω)
    (a : E → J → ℝ) (i : E → J) (b : E → ℝ)
    (ha : ∀ e j, 0 ≤ a e j) (budget : ∀ e, ∑ j, a e j ≤ 1)
    (light : ∀ e, a e (i e) ≤ 1/16) (hb : ∀ e, 0 ≤ b e) :
    Real.exp (3 * Real.log 2 * ∑ e, b e) ≤
    ∑ x, d.w x * Real.exp (192 * Real.log 2 *
      ∑ e, b e * saved d (a e) (i e) x) := by
  let X (x : Ω) := ∑ e, b e * saved d (a e) (i e) x
  have mean : (∑ e, b e) * (1/64) ≤ ∑ x, d.w x * X x := by
    dsimp [X]
    simp_rw [sum_mul, mul_sum]
    rw [sum_comm (s := (univ : Finset Ω))]
    refine sum_le_sum fun e _ => ?_
    have h := light_hit d (a e) (i e) (ha e) (budget e) (light e)
    refine (mul_le_mul_of_nonneg_left h (hb e)).trans ?_
    rw [mul_sum]
    exact le_of_eq (sum_congr rfl fun x _ => by ring)
  let p (x : Ω) := 192 * Real.log 2 * X x
  have jensen := convexOn_exp.map_sum_le (p := p) (fun x _ => d.nonneg x)
    d.prob (fun _ _ => Set.mem_univ _)
  simp only [smul_eq_mul] at jensen
  apply le_trans _ jensen
  apply Real.exp_le_exp.mpr
  calc
    _ ≤ 192 * Real.log 2 * ∑ x, d.w x * X x := by
      have pos : 0 < Real.log 2 := Real.log_pos (by norm_num)
      linarith [mul_le_mul_of_nonneg_left mean pos.le]
    _ = _ := by
      rw [mul_sum]
      exact sum_congr rfl fun x _ => by dsimp [p]; ring

#print axioms thin_moment

#print axioms light_hit
end DepthFiveCheck
