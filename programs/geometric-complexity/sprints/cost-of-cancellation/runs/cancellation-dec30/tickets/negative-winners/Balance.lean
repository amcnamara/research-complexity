import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace WinnerCount

open Module

section
variable {W X Y : Type*} [AddCommGroup W] [Module ℝ W] [FiniteDimensional ℝ W]
    [AddCommGroup X] [Module ℝ X] [FiniteDimensional ℝ X]
    [AddCommGroup Y] [Module ℝ Y] [FiniteDimensional ℝ Y]

/-- The lift of the polar has variables (row multipliers, price).
    A is the matrix of row normals as columns, T the transposed output,
    and mass the sum of the multipliers. -/
def equations (A : W →ₗ[ℝ] X) (T : Y →ₗ[ℝ] X) (mass : W →ₗ[ℝ] ℝ) :
    W × Y →ₗ[ℝ] X × ℝ :=
  ((A.comp (LinearMap.fst ℝ W Y)) - (T.comp (LinearMap.snd ℝ W Y))).prod
    (mass.comp (LinearMap.fst ℝ W Y))

/-- Surjectivity of A and one normalized zero combination suffice to
    give the precise dimension of the direction space of the equations. -/
theorem balance (A : W →ₗ[ℝ] X) (T : Y →ₗ[ℝ] X) (mass : W →ₗ[ℝ] ℝ)
    (hA : Function.Surjective A) (z : W) (hz : A z = 0) (hm : mass z = 1) :
    finrank ℝ X + 1 + finrank ℝ (LinearMap.ker (equations A T mass)) =
      finrank ℝ W + finrank ℝ Y := by
  have he : Function.Surjective (equations A T mass) := by
    rintro ⟨x, t⟩
    obtain ⟨w, hw⟩ := hA x
    refine ⟨(w + (t - mass w) • z, 0), ?_⟩
    simp [equations, hw, hz, hm]
  have h := (equations A T mass).finrank_range_add_finrank_ker
  rw [LinearMap.range_eq_top.mpr he, finrank_top, finrank_prod, finrank_prod,
      finrank_self] at h
  exact h
end

/-- Exponential majorant for each binomial with the tilt fixed at 1/2. -/
theorem tilt (p q : ℕ) :
    (p.choose q : ℝ) ≤ (3 / 2 : ℝ) ^ p * 2 ^ q := by
  induction p generalizing q with
  | zero =>
    cases q with
    | zero => simp
    | succ q => simp only [Nat.choose_zero_succ, Nat.cast_zero]; positivity
  | succ p ih =>
    cases q with
    | zero =>
      simpa using (one_le_pow₀ (show (1 : ℝ) ≤ 3 / 2 by norm_num) (n := p + 1))
    | succ q =>
      rw [Nat.choose_succ_succ, Nat.cast_add, pow_succ, pow_succ (2 : ℝ)]
      have h := ih (q + 1)
      rw [pow_succ (2 : ℝ)] at h
      linarith [ih q]

/-- Each term in the cyclic vertex count after complementing its
    lower index satisfies these two integer inequalities. -/
theorem cyclicTerm (s d p q : ℕ) (hp : 2 * p + d ≤ 2 * s) (hq : 2 * q ≤ d) :
    (p.choose q : ℝ) ^ 2 ≤ (3 / 2 : ℝ) ^ (2 * s) * (4 / 3 : ℝ) ^ d := by
  have hu := pow_le_pow_right₀ (by norm_num : (1 : ℝ) ≤ 3 / 2) hp
  have hv := pow_le_pow_right₀ (by norm_num : (1 : ℝ) ≤ 2) hq
  calc
    (p.choose q : ℝ) ^ 2 ≤ ((3 / 2 : ℝ) ^ p * 2 ^ q) ^ 2 :=
      pow_le_pow_left₀ (by positivity) (tilt p q) 2
    _ = (3 / 2 : ℝ) ^ (2 * p + d) * (4 / 3 : ℝ) ^ d * 2 ^ (2 * q) / 2 ^ d := by
      rw [pow_add, mul_assoc ((3 / 2 : ℝ) ^ (2 * p)), ← mul_pow,
        show (3 / 2 : ℝ) * (4 / 3) = 2 by norm_num, mul_pow,
        ← pow_mul, ← pow_mul, Nat.mul_comm p 2, Nat.mul_comm q 2]
      exact (eq_div_iff (by positivity : (2 : ℝ) ^ d ≠ 0)).mpr (by ring)
    _ ≤ (3 / 2 : ℝ) ^ (2 * s) * (4 / 3 : ℝ) ^ d * 2 ^ d / 2 ^ d := by
      gcongr
    _ = _ := mul_div_cancel_right₀ _ (by positivity)

/-- Combine the two squared face bounds. C includes the binomial
    incidence allowance on the polar side. r denotes the output
    dimension minus one. -/
theorem combine (s d e r : ℕ) (J C : ℝ) (hd : d + e = s + r)
    (hx : J ^ 2 ≤ 4 * (3 / 2 : ℝ) ^ (2 * s) * (4 / 3 : ℝ) ^ d)
    (hy : J ^ 2 ≤ 4 * (3 / 2 : ℝ) ^ (2 * s) * (4 / 3 : ℝ) ^ e * C ^ 2) :
    J ^ 4 ≤ 16 * (27 / 4 : ℝ) ^ s * (4 / 3 : ℝ) ^ r * C ^ 2 := by
  calc
    J ^ 4 = J ^ 2 * J ^ 2 := by ring
    _ ≤ _ := mul_le_mul hx hy (sq_nonneg J) (by positivity)
    _ = 16 * (3 / 2 : ℝ) ^ (4 * s) * (4 / 3 : ℝ) ^ (d + e) * C ^ 2 := by
      rw [pow_add, show 4 * s = 2 * s + 2 * s by omega, pow_add]
      ring
    _ = _ := by
      rw [hd, pow_add, pow_mul, show (27 / 4 : ℝ) = (3 / 2) ^ 4 * (4 / 3) by norm_num,
        mul_pow]
      ring

#print axioms balance
#print axioms tilt
#print axioms cyclicTerm
#print axioms combine

end WinnerCount
