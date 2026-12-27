import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! A numerical lemma for every dyadic cut. Densities and normalized ranks
    are real. The two rank inequalities in join are hypotheses. -/

namespace TapeClaims

inductive Tree : ℕ → ℝ → ℝ → Prop
  | white : Tree 0 0 0
  | black : Tree 0 1 0
  | join {p : ℕ} {a b x y z : ℝ}
      (left : Tree p a x) (right : Tree p b y)
      (inside : x + y ≤ 2 * z) (across : ((a-b)/2)^2 ≤ z^2) :
      Tree (p+1) ((a+b)/2) z

private def f (a : ℝ) := a * (1-a)

private theorem average {p a b x y z : ℝ}
    (hp : 0 ≤ p) (hx : 0 ≤ x) (hy : 0 ≤ y) (inside : x + y ≤ 2 * z)
    (h₀ : 2 * (f a)^2 ≤ p * x^2) (h₁ : 2 * (f b)^2 ≤ p * y^2) :
    2 * ((f a + f b)/2)^2 ≤ p * z^2 := by
  have aux (v w : ℝ) (hw : 0 ≤ w) (h : 2 * v^2 ≤ p * w^2) :
      |v| ≤ Real.sqrt (p/2) * w := by
    apply (sq_le_sq₀ (by positivity) (by positivity)).mp
    rw [sq_abs, mul_pow, Real.sq_sqrt (by positivity)]
    linarith
  have hsum : |(f a + f b)/2| ≤ Real.sqrt (p/2) * z := by
    rw [abs_div, abs_of_pos (by norm_num : (0:ℝ) < 2)]
    have hb := mul_le_mul_of_nonneg_left inside (Real.sqrt_nonneg (p/2))
    linarith [abs_add_le (f a) (f b), aux _ _ hx h₀, aux _ _ hy h₁]
  have h := pow_le_pow_left₀ (abs_nonneg _) hsum 2
  rw [sq_abs, mul_pow, Real.sq_sqrt (by positivity)] at h
  linarith

private theorem step {p a b z : ℝ}
    (hs : 2 * ((f a + f b)/2)^2 ≤ p * z^2)
    (hd : ((a-b)/2)^2 ≤ z^2) :
    2 * (f ((a+b)/2))^2 ≤ (p+1) * z^2 := by
  let m := (f a + f b)/2
  let d := ((a-b)/2)^2
  have e : f ((a+b)/2) = m + d := by unfold m d f; ring
  have hd0 : 0 ≤ d := sq_nonneg _
  have upper : m+d ≤ 1/4 := by
    rw [← e]
    unfold f
    nlinarith [sq_nonneg ((a+b)/2-1/2)]
  have small : 2 * (2*m + d) ≤ 1 := by linarith
  have diff := mul_le_mul_of_nonneg_right small hd0
  change 2 * m^2 ≤ p * z^2 at hs
  change d ≤ z^2 at hd
  rw [e]
  nlinarith

/-- Every such tree of depth p has squared rank density at least
    twice the squared color variance divided by p when p is positive. -/
theorem density {p : ℕ} {u z : ℝ} (h : Tree p u z) :
    0 ≤ z ∧ 2 * (u * (1-u))^2 ≤ (p : ℝ) * z^2 := by
  induction h with
  | white => norm_num
  | black => norm_num
  | @join p a b x y z _ _ inside across ih₀ ih₁ =>
    refine ⟨by linarith [ih₀.1, ih₁.1], ?_⟩
    rw [Nat.cast_add, Nat.cast_one]
    exact step (average (p := p) (a := a) (b := b)
      (by positivity) ih₀.1 ih₁.1 inside ih₀.2 ih₁.2) across

#print axioms density
end TapeClaims
