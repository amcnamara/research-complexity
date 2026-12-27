import Mathlib.Analysis.Convex.SpecificFunctions.Basic
import Mathlib.Analysis.Convex.Jensen
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp

/-!
The comparison in (E) on finite probability spaces. Log costs fed to
`relax` are in natural units, including the factor two from Cauchy-Schwarz.
No independence of the injection event, cutoff and hit costs is assumed.
-/

namespace Retained

open Finset
variable {J Ω A : Type} [Fintype J] [Fintype Ω] [Fintype A]

/-- For one pair of roles, charge a failure to one of two extra exposures.
Here `ka` and `kb` are the extra loads divided by the allowance, zero when
the common factor is absent. For a single hit one load may be zero. -/
theorem pair (q keep live ka kb : J → ℝ) (θ : ℝ)
    (hq : ∀ j, 0 ≤ q j)
    (hk : ∑ j, q j * keep j = θ / 4)
    (ha : ∑ j, q j * ka j ≤ θ / 16)
    (hb : ∑ j, q j * kb j ≤ θ / 16)
    (hfail : ∀ j, keep j ≤ live j + ka j + kb j) :
    θ / 8 ≤ ∑ j, q j * live j := by
  have h := sum_le_sum (s := univ) (fun j _ =>
    mul_le_mul_of_nonneg_left (hfail j) (hq j))
  simp only [mul_add, sum_add_distrib] at h
  linarith

/-- Each slot is a light hit or a later endpoint with a designated anchor.
A pair may share its anchor with other pairs. `cap` prevents double billing. -/
theorem harvest (q : J → ℝ) (weight : A → ℝ) (live : A → J → ℝ)
    (cost : J → ℝ) (θ : ℝ) (hq : ∀ j, 0 ≤ q j) (hw : ∀ a, 0 ≤ weight a)
    (survive : ∀ a, θ / 8 ≤ ∑ j, q j * live a j)
    (cap : ∀ j, ∑ a, weight a * live a j ≤ cost j) :
    θ / 8 * ∑ a, weight a ≤ ∑ j, q j * cost j := by
  rw [mul_comm, sum_mul]
  calc
    _ ≤ ∑ a, weight a * (∑ j, q j * live a j) :=
      sum_le_sum fun a _ => mul_le_mul_of_nonneg_left (survive a) (hw a)
    _ = ∑ j, q j * (∑ a, weight a * live a j) := by
      simp only [mul_sum]
      rw [sum_comm]
      exact sum_congr rfl fun j _ => sum_congr rfl fun a _ => mul_left_comm _ _ _
    _ ≤ _ := sum_le_sum fun j _ => mul_le_mul_of_nonneg_left (cap j) (hq j)

/-- Conditional expectation of the original cost is bounded by twice
the *unconditional* moment with only the retained cutoff. -/
theorem relax (p : Ω → ℝ) (q : J → ℝ) (valid : Ω → Prop) [DecidablePred valid]
    (D Z : Ω → ℝ) (d z : Ω → J → ℝ) (θ T : ℝ)
    (hp : ∀ x, 0 ≤ p x) (hq : ∀ j, 0 ≤ q j) (hθ : 0 < θ)
    (hq1 : ∑ j, q j = 1)
    (hI : 1 / 2 ≤ ∑ x, if valid x then p x else 0)
    (hd : ∀ x j, d x j ≤ D x)
    (hZ : ∀ x, valid x → D x ≤ T → θ / 8 * Z x ≤ ∑ j, q j * z x j) :
    (∑ x, p x * (if valid x ∧ D x ≤ T then Real.exp (Z x) else 0)) /
      (∑ x, if valid x then p x else 0) ≤
    2 * ∑ j, q j * ∑ x, p x *
      (if d x j ≤ T then Real.exp (8 / θ * z x j) else 0) := by
  let f (x : Ω) (j : J) := if d x j ≤ T then Real.exp (8 / θ * z x j) else 0
  have f0 (x : Ω) (j : J) : 0 ≤ f x j := by
    unfold f
    split
    · exact (Real.exp_pos _).le
    · exact le_rfl
  have one (x : Ω) :
      (if valid x ∧ D x ≤ T then Real.exp (Z x) else 0) ≤ ∑ j, q j * f x j := by
    split
    · next h =>
        have hcap j : d x j ≤ T := (hd x j).trans h.2
        have hs : Z x ≤ ∑ j, q j * (8 / θ * z x j) := by
          calc
            _ = (8 / θ) * (θ / 8 * Z x) := by
              field_simp
              ring
            _ ≤ (8 / θ) * ∑ j, q j * z x j :=
              mul_le_mul_of_nonneg_left (hZ x h.1 h.2) (by positivity)
            _ = _ := by
              rw [mul_sum]
              exact sum_congr rfl fun j _ => mul_left_comm _ _ _
        apply (Real.exp_le_exp.mpr hs).trans
        simpa only [smul_eq_mul, f, if_pos (hcap _)] using
          (convexOn_exp.map_sum_le (p := fun j => 8 / θ * z x j)
            (fun j _ => hq j) hq1 (fun _ _ => Set.mem_univ _))
    · exact sum_nonneg fun j _ => mul_nonneg (hq j) (f0 x j)
  let R := ∑ j, q j * ∑ x, p x * f x j
  have r0 : 0 ≤ R := sum_nonneg fun j _ => mul_nonneg (hq j)
    (sum_nonneg fun x _ => mul_nonneg (hp x) (f0 x j))
  have i0 : 0 < ∑ x, if valid x then p x else 0 :=
    lt_of_lt_of_le (by norm_num) hI
  rw [div_le_iff₀ i0]
  calc
    _ ≤ ∑ x, p x * ∑ j, q j * f x j :=
      sum_le_sum fun x _ => mul_le_mul_of_nonneg_left (one x) (hp x)
    _ = R := by
      unfold R
      simp only [mul_sum]
      rw [sum_comm]
      exact sum_congr rfl fun j _ => sum_congr rfl fun x _ => mul_left_comm _ _ _
    _ = 2 * R * (1 / 2) := by ring
    _ ≤ _ := mul_le_mul_of_nonneg_left hI (mul_nonneg (by norm_num) r0)

#print axioms pair
#print axioms harvest
#print axioms relax

end Retained
