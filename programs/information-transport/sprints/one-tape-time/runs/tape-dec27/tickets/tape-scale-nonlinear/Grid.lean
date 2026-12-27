import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Data.Fintype.Powerset
import Mathlib.Algebra.Order.BigOperators.Group.Finset

/-!
A dyadic polarizing walk. The error from taking a floor is bounded by
one mesh unit e. B is a threshold on the square root of the distance.
-/

namespace PolynomialGrid

open Real Finset

theorem normalized (u : ℝ) (lo : 0 ≤ u) (hi : u ≤ 1) :
    (√(1-u) + √(1+u)) / 2 ≤ 1 - u^2 / 8 := by
  have h₁ : 0 ≤ 1-u := by linarith
  have h₂ : 0 ≤ 1+u := by linarith
  have hsq : u^2 ≤ 1 := by nlinarith
  have hp : √(1-u) * √(1+u) ≤ 1 - u^2 / 2 := by
    rw [← sqrt_mul h₁]
    apply sqrt_le_iff.mpr
    constructor
    · linarith
    · nlinarith [sq_nonneg (u^2)]
  apply (sq_le_sq₀ (by positivity) (by linarith : 0 ≤ 1 - u^2 / 8)).mp
  nlinarith [sq_sqrt h₁, sq_sqrt h₂, sq_nonneg (u^2)]

theorem step (y a ρ e B : ℝ) (hy : |y| ≤ 1) (ha : 0 ≤ a) (hs : a ≤ 1 - |y|)
    (hr : 0 < ρ) (hb : 0 ≤ B) (he : 2*e ≤ ρ * B^2)
    (grid : ρ * (1 - |y|) - e ≤ a) :
    (√(1 - |y+a|) + √(1 - |y-a|)) / 2 ≤
      (1 - ρ^2 / 32) * √(1 - |y|) + (ρ^2 / 32) * B := by
  let D := 1 - |y|
  have hd : 0 ≤ D := sub_nonneg.mpr hy
  have oriented : (√(1 - |y+a|) + √(1 - |y-a|)) / 2 ≤
      (√(D-a) + √(D+a)) / 2 := by
    dsimp [D]
    rcases le_total 0 y with h|h
    · rw [abs_of_nonneg h]
      exact div_le_div_of_nonneg_right (add_le_add
        (sqrt_le_sqrt (by linarith [le_abs_self (y+a)]))
        (sqrt_le_sqrt (by linarith [le_abs_self (y-a)]))) (by norm_num)
    · rw [abs_of_nonpos h, add_comm (√(_ - a))]
      exact div_le_div_of_nonneg_right (add_le_add
        (sqrt_le_sqrt (by linarith [neg_le_abs (y+a)]))
        (sqrt_le_sqrt (by linarith [neg_le_abs (y-a)]))) (by norm_num)
  refine oriented.trans ?_
  change a ≤ D at hs
  change ρ * D - e ≤ a at grid
  change _ ≤ (1 - ρ^2 / 32) * √D + (ρ^2 / 32) * B
  rcases hd.eq_or_lt with hz|hpos
  · have hz' : a = 0 := by linarith
    rw [← hz, hz']
    simp
    positivity
  have hu : a/D ≤ 1 := (div_le_one hpos).mpr hs
  have h₁ : D - a = D*(1 - a/D) := by field_simp
  have h₂ : D + a = D*(1 + a/D) := by field_simp
  rw [h₁, h₂, sqrt_mul hd, sqrt_mul hd, ← mul_add, mul_div_assoc]
  refine (mul_le_mul_of_nonneg_left (normalized _ (by positivity) hu)
    (sqrt_nonneg D)).trans ?_
  rcases le_total (√D) B with h|h
  · nlinarith [mul_nonneg (sq_nonneg (a/D)) (sqrt_nonneg D),
      mul_le_mul_of_nonneg_left h (sq_nonneg ρ)]
  · have hd' : B^2 ≤ D := by simpa only [sq_sqrt hd] using
      (sq_le_sq₀ hb (sqrt_nonneg D)).mpr h
    have he' : 2*e ≤ ρ * D := he.trans (mul_le_mul_of_nonneg_left hd' hr.le)
    have hlo : ρ / 2 ≤ a/D := by
      rw [le_div_iff₀ hpos, div_mul_eq_mul_div, div_le_iff₀ (by norm_num : (0:ℝ) < 2)]
      exact le_trans (b := 2 * (ρ * D - e)) (by linarith only [he'])
        (by rw [mul_comm a]; exact mul_le_mul_of_nonneg_left grid (by norm_num))
    have hsquare := (sq_le_sq₀ (by positivity) (div_nonneg ha hd)).mpr hlo
    nlinarith [mul_le_mul_of_nonneg_left hsquare (sqrt_nonneg D),
      mul_nonneg (sq_nonneg ρ) hb]

theorem iterate (m : ℕ → ℝ) (B c : ℝ) (hb : 0 ≤ B) (hc : c ≤ 1) (start : m 0 ≤ 1)
    (progress : ∀ t, m (t+1) ≤ (1-c) * m t + c * B) (t : ℕ) :
    m t ≤ (1-c)^t + B := by
  induction t with
  | zero => rw [pow_zero]; linarith
  | succ t ih =>
    have h := mul_le_mul_of_nonneg_left ih (sub_nonneg.mpr hc)
    rw [pow_succ]
    nlinarith [progress t]

/-- If every fixed set of k coordinates is corrected on at most M
seeds, only a small set of seeds can need at least k corrections. -/
theorem overflow {I Ω : Type*} [Fintype I] [Fintype Ω] [DecidableEq I]
    [DecidableEq Ω] (flips : Ω → Finset I) (k M : ℕ)
    (small : ∀ s : Finset I, #s = k → #{x | s ⊆ flips x} ≤ M) :
    #{x | k ≤ #(flips x)} ≤ (Fintype.card I).choose k * M := by
  let sets := powersetCard k (univ : Finset I)
  let covers := fun s : Finset I => univ.filter fun x => s ⊆ flips x
  have sub : univ.filter (fun x => k ≤ #(flips x)) ⊆ sets.biUnion covers := by
    intro x hx
    obtain ⟨s, hs, he⟩ := exists_subset_card_eq (mem_filter.mp hx).2
    exact mem_biUnion.mpr ⟨s, mem_powersetCard.mpr ⟨subset_univ s, he⟩,
      mem_filter.mpr ⟨mem_univ x, hs⟩⟩
  have bound := (card_le_card sub).trans (card_biUnion_le_card_mul sets covers M
    (fun s hs => small s (mem_powersetCard.mp hs).2))
  simpa only [sets, card_powersetCard, card_univ] using bound

#print axioms normalized
#print axioms step
#print axioms iterate
#print axioms overflow

end PolynomialGrid
