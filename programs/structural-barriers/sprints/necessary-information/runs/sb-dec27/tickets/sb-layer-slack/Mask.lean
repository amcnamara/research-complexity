import Mathlib.Analysis.SpecialFunctions.Trigonometric.Series
import Mathlib.Analysis.Convex.SpecificFunctions.Basic
import Mathlib.Algebra.Order.BigOperators.Expect
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.NormNum

open Finset Real
open scoped BigOperators

noncomputable section
namespace Slack

/-! Adapt the menu and product argument in sb-check-coins/Choice.lean
at 558727e7d40f1b3c4dd4248b03ce48a6d1459e49. Each menu entry can
choose different coordinates and inspect every bit OUTSIDE its own
fixed mask. The choice of menu entry can inspect the entire table. -/

variable {I : Type} [Fintype I] [DecidableEq I]

def gain (b : Option Bool) (x : Bool) : ℝ :=
  match b with
  | none => 0
  | some y => if x = y then 5 else -7

def points (b : I → Option Bool) (x : I → Bool) := ∑ i, gain (b i) (x i)

lemma fair (b : Option Bool) : (𝔼 x, exp (gain b x / 18)) ≤ 1 := by
  have bound := cosh_le_exp_half_sq (1 / 3)
  rw [cosh_eq] at bound
  have aux : (exp (5/18) + exp (-7/18)) / 2 ≤ 1 := by
    rw [show (5:ℝ)/18 = 1/3 - (1/3)^2/2 by norm_num,
      show (-7:ℝ)/18 = -(1/3) - (1/3)^2/2 by norm_num, exp_sub, exp_sub]
    rw [← add_div, div_right_comm]
    exact (div_le_one (exp_pos _)).mpr bound
  rw [Fintype.expect_eq_sum_div_card, Fintype.sum_bool]
  rcases b with _ | b
  · norm_num [gain]
  cases b <;> simpa [gain, add_comm] using aux

theorem moment (b : I → Option Bool) : (𝔼 x, exp (points b x / 18)) ≤ 1 := by
  have factor : (𝔼 x, exp (points b x / 18)) =
      ∏ i, 𝔼 z, exp (gain (b i) z / 18) := by
    have parts (x : I → Bool) : points b x / 18 = ∑ i, gain (b i) (x i) / 18 := by
      simp only [points, div_eq_mul_inv, sum_mul]
    simp only [parts, Fintype.expect_eq_sum_div_card, exp_sum,
      Fintype.card_fun, Nat.cast_pow, prod_div_distrib, prod_const, card_univ]
    rw [Fintype.prod_sum (fun i z => exp (gain (b i) z / 18))]
  rw [factor]
  exact (prod_le_prod (fun _ _ => expect_nonneg fun _ _ => (exp_pos _).le)
    (fun i _ => fair (b i))).trans (by simp)

private def mix (D : Finset I) (x y : I → Bool) (i : I) :=
  if i ∈ D then y i else x i

private def flipPart (D : Finset I) (p : (I → Bool) × (I → Bool)) :=
  (mix D p.1 p.2, mix D p.2 p.1)

omit [Fintype I] in
private theorem twice (D : Finset I) : Function.Involutive (flipPart D) := by
  intro p
  ext i <;> by_cases h : i ∈ D <;> simp [flipPart, mix, h]

private lemma doubleMean {X : Type} [Fintype X] (f : X × X → ℝ) :
    (𝔼 p, f p) = 𝔼 x, 𝔼 y, f (x,y) := by
  simp only [Fintype.expect_eq_sum_div_card, Fintype.card_prod, Nat.cast_mul,
    Fintype.sum_prod_type, div_eq_mul_inv, ← sum_mul]
  ring

/-- The set of predictions, including which indices get no prediction,
must be fixed by the complement of D. -/
structure Forecast (I : Type) where
  mask : Finset I
  guess : (I → Bool) → I → Option Bool
  outside : ∀ x i, i ∉ mask → guess x i = none
  stable : ∀ x y, (∀ i, i ∉ mask → x i = y i) → guess x = guess y

def Forecast.score (F : Forecast I) (x : I → Bool) := points (F.guess x) x

theorem hidden (F : Forecast I) : (𝔼 x, exp (F.score x / 18)) ≤ 1 := by
  let g := fun p : (I → Bool) × (I → Bool) => exp (F.score p.1 / 18)
  let f := fun p : (I → Bool) × (I → Bool) => exp (points (F.guess p.1) p.2 / 18)
  have eq : (𝔼 p, f p) = 𝔼 p, g p := by
    apply Fintype.expect_equiv (twice F.mask).toPerm
    rintro ⟨x,y⟩
    change exp (points (F.guess x) y / 18) =
      exp (points (F.guess (mix F.mask x y)) (mix F.mask x y) / 18)
    rw [← F.stable x (mix F.mask x y) (by intro i hi; simp [mix,hi])]
    congr 2
    exact sum_congr rfl (fun i _ => by
      by_cases h : i ∈ F.mask
      · simp [mix, h]
      simp [F.outside x i h, gain])
  rw [doubleMean f, doubleMean g] at eq
  simp only [g, Fintype.expect_const] at eq
  rw [← eq]
  exact expect_le univ_nonempty (fun x _ => moment (F.guess x))

/-- A data-dependent selection of an exit has a logarithmic score budget. -/
theorem exit_score {W : Type} [Fintype W] [Nonempty W]
    (F : W → Forecast I) (choose : (I → Bool) → W) :
    (𝔼 x, (F (choose x)).score x) ≤ 18 * log (Fintype.card W) := by
  let y := log (Fintype.card W)
  have cost : (𝔼 x, exp ((F (choose x)).score x / 18)) ≤ exp y := by
    calc
      _ ≤ 𝔼 x, ∑ w, exp ((F w).score x / 18) := by
        refine expect_le_expect fun x _ => ?_
        exact single_le_sum (f := fun w => exp ((F w).score x / 18))
          (fun _ _ => (exp_pos _).le) (mem_univ (choose x))
      _ = ∑ w, 𝔼 x, exp ((F w).score x / 18) := expect_sum_comm _ _ _
      _ ≤ ∑ _w : W, (1:ℝ) := sum_le_sum fun w _ => hidden (F w)
      _ = exp y := by simp [y, exp_log (show (0:ℝ) < Fintype.card W by positivity)]
  have tang : (𝔼 x, ((F (choose x)).score x / 18 - y + 1)) ≤
      𝔼 x, exp ((F (choose x)).score x / 18) / exp y := by
    refine expect_le_expect fun _ _ => ?_
    rw [← exp_sub]
    exact add_one_le_exp _
  rw [expect_add_distrib, expect_sub_distrib, Fintype.expect_const,
    Fintype.expect_const, ← expect_div, ← expect_div] at tang
  have h := tang.trans ((div_le_one (exp_pos _)).mpr cost)
  unfold y at h
  linarith

#print axioms hidden
#print axioms exit_score
end Slack
