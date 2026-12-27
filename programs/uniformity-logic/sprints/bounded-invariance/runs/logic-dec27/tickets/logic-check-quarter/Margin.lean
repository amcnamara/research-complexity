import Mathlib.Data.Real.Irrational
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- X and Y are the shifted populations. No divisibility assumption on b.
   The hypotheses below allow arbitrary extra vertices and even single lost votes. -/
namespace QuarterCheck

def margin (n b : ℤ) := 8*b*(n-b)-n^2
def floorCost (X Y : ℤ) := 4*(X^2+2*Y^2)-1
def peak (X Y : ℤ) := 4*X*Y
def ideal (X Y : ℤ) := 8*(peak X Y)^2 - (floorCost X Y)^2

theorem losses (X Y n b : ℤ) :
    margin n b = ideal X Y - 8*(peak X Y - b)*(peak X Y + b) -
    (n-4*b-floorCost X Y)*(n-4*b+floorCost X Y) := by
  unfold margin ideal
  ring

theorem horizontal (X Y : ℤ) :
    ideal X Y = (4*X)^2 - (4*(2*Y^2-X^2)-1)^2 := by
  unfold ideal peak floorCost
  ring

theorem vertical (X Y : ℤ) :
    ideal X Y = 32*Y^2 - (4*(2*Y^2-X^2)+1)^2 := by
  unfold ideal peak floorCost
  ring

private theorem offDiagonal {X Y : ℤ} (hx : 0 < X) (hy : 0 < Y) :
    0 < (X^2-2*Y^2)^2 := by
  apply sq_pos_of_ne_zero
  intro h
  have he : (X : ℝ)^2 = 2*(Y : ℝ)^2 := by exact_mod_cast sub_eq_zero.mp h
  have xp : (0:ℝ) < X := by exact_mod_cast hx
  have yp : (0:ℝ) < Y := by exact_mod_cast hy
  apply (irrational_iff_ne_rational _).mp irrational_sqrt_two X Y
  apply (eq_div_iff yp.ne').mpr
  apply (sq_eq_sq₀ (by positivity) xp.le).mp
  rw [mul_pow, Real.sq_sqrt (by norm_num), he]

private theorem ceiling {X Y : ℤ} (hx : 0 < X) (hy : 0 < Y) :
    ideal X Y ≤ 8 * peak X Y := by
  unfold peak
  rcases le_total X Y with lo|hi
  · rw [horizontal]
    nlinarith only [mul_le_mul_of_nonneg_left lo hx.le, sq_nonneg X,
      sq_nonneg (4*(2*Y^2-X^2)-1)]
  · rw [vertical]
    nlinarith only [mul_le_mul_of_nonneg_right hi hy.le,
      sq_nonneg (4*(2*Y^2-X^2)+1)]

theorem sharp {X Y n b : ℤ} (hx : 0 < X) (hy : 0 < Y)
    (hb : 0 ≤ b) (hi : b ≤ peak X Y) (lo : floorCost X Y ≤ n-4*b) :
    0 ≤ margin n b ↔
      b = peak X Y ∧ n-4*b = floorCost X Y ∧
      X^2-X < 2*Y^2 ∧ 2*Y^2 ≤ X^2+X := by
  have cost : 0 < floorCost X Y := by
    unfold floorCost
    have := sq_pos_of_ne_zero hx.ne'
    have := sq_nonneg Y
    omega
  have lower : 4 ≤ peak X Y := by
    unfold peak
    have : 1 ≤ X * Y := Int.add_one_le_iff.mpr (mul_pos hx hy)
    linarith
  have base : margin n b = 8*b^2 - (n-4*b)^2 := by unfold margin; ring
  have feasible : 0 ≤ ideal X Y ↔ X^2-X < 2*Y^2 ∧ 2*Y^2 ≤ X^2+X := by
    rw [horizontal, sub_nonneg, sq_le_sq, abs_of_pos (show 0 < 4*X by omega), abs_le]
    omega
  constructor
  · intro hit
    have exactCount : b = peak X Y := by
      by_contra miss
      have cap := ceiling hx hy
      unfold ideal at cap
      have bv := (sq_le_sq₀ hb (show 0 ≤ peak X Y - 1 by omega)).mpr
        (show b ≤ peak X Y - 1 by omega)
      have cv := (sq_le_sq₀ cost.le (cost.le.trans lo)).mpr lo
      linarith only [hit, base, cap, bv, cv, lower]
    have exactSize : n-4*b = floorCost X Y := by
      by_contra diff
      have more : floorCost X Y + 1 ≤ n-4*b := by omega
      have cv := (sq_le_sq₀ (by omega : 0 ≤ floorCost X Y + 1) (cost.le.trans lo)).mpr more
      have apart : 8*(peak X Y)^2 < (floorCost X Y + 1)^2 := by
        unfold peak floorCost
        linarith only [offDiagonal hx hy]
      rw [exactCount] at base cv hit
      linarith only [hit, base, cv, apart]
    rw [base, exactSize, exactCount] at hit
    exact ⟨exactCount, exactSize, feasible.mp hit⟩
  · rintro ⟨votes, size, near⟩
    rw [base, size, votes]
    exact feasible.mpr near

theorem rounding {X Y : ℤ} (hx : 0 < X) (hy : 0 < Y) :
    (X^2-X < 2*Y^2 ∧ 2*Y^2 ≤ X^2+X) ↔
    |(X : ℝ) - Real.sqrt 2 * Y| < 1/2 := by
  have x1 : (1:ℝ) ≤ X := by exact_mod_cast (show 1 ≤ X by omega)
  have yp : (0:ℝ) < Y := by exact_mod_cast hy
  have mid : (0:ℝ) ≤ 2 * Real.sqrt 2 * Y := by positivity
  have lo := sq_lt_sq₀ (by linarith : 0 ≤ 2*(X : ℝ)-1) mid
  have hi := sq_lt_sq₀ mid (by linarith : 0 ≤ 2*(X : ℝ)+1)
  have midSq : (2 * Real.sqrt 2 * Y)^2 = 8*(Y : ℝ)^2 := by
    rw [mul_pow, mul_pow, Real.sq_sqrt (by norm_num)]
    ring
  rw [midSq] at lo hi
  have intCase : (X^2-X < 2*Y^2 ∧ 2*Y^2 ≤ X^2+X) ↔
      (2*X-1)^2 < 8*Y^2 ∧ 8*Y^2 < (2*X+1)^2 := by
    rw [show (2*X-1)^2 = 4*X^2-4*X+1 by ring,
        show (2*X+1)^2 = 4*X^2+4*X+1 by ring]
    omega
  rw [intCase, abs_lt]
  have cast : ((2*X-1)^2 < 8*Y^2 ∧ 8*Y^2 < (2*X+1)^2) ↔
      (2*(X : ℝ)-1)^2 < 8*(Y : ℝ)^2 ∧ 8*(Y : ℝ)^2 < (2*(X : ℝ)+1)^2 := by
    norm_cast
  rw [cast, lo, hi]
  constructor <;> rintro ⟨_, _⟩ <;> constructor <;> linarith

#print axioms losses
#print axioms horizontal
#print axioms vertical
#print axioms sharp
#print axioms rounding
end QuarterCheck
