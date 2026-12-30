import Mathlib.Data.Real.Basic
import Mathlib.Analysis.Convex.Combination
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Abel
import Mathlib.Tactic.Ring

/- Convex propagation in the selection test and the cost estimates for hidden payments. -/
namespace PayloadParts

open Finset

/-- A linear loss vanishing on a family of lifts is valid everywhere if it is
valid on the fiber of the barycenter. The affine span hypothesis is expressed
by the coefficients of the tested point in the projected anchors. Unit scale
lets us use linear observation and loss maps. -/
theorem propagate {E W I : Type*} [AddCommGroup E] [Module ℝ E]
    [AddCommGroup W] [Module ℝ W] [Fintype I]
    (V : Set E) (hc : Convex ℝ V) (π : E →ₗ[ℝ] W) (L : E →ₗ[ℝ] ℝ)
    (z : I → E) (hz : ∀ i, z i ∈ V) (ht : ∀ i, L (z i) = 0)
    (μ : ℝ) (hp : 0 < μ) (hm : ∑ _i : I, μ = 1)
    (hb : ∀ y ∈ V, π y = ∑ i, μ • π (z i) → 0 ≤ L y)
    (x : E) (hx : x ∈ V) (a : I → ℝ)
    (ha : ∑ i, a i = 1) (he : π x = ∑ i, a i • π (z i)) : 0 ≤ L x := by
  let D : ℝ := 1 + ∑ i, |a i|
  have hD : 0 < D := add_pos_of_pos_of_nonneg zero_lt_one
    (sum_nonneg fun _ _ => abs_nonneg _)
  let θ := μ / D
  have hθ : 0 < θ := div_pos hp hD
  have hθD : θ * D = μ := div_mul_cancel₀ _ hD.ne'
  have step (i : I) : 0 ≤ μ - θ * a i := by
    have h : |a i| ≤ ∑ j, |a j| :=
      single_le_sum (f := fun j => |a j|) (fun _ _ => abs_nonneg _) (mem_univ i)
    have hil : a i ≤ D := by
      dsimp [D]
      linarith [le_abs_self (a i)]
    exact sub_nonneg.mpr ((mul_le_mul_of_nonneg_left hil hθ.le).trans hθD.le)
  let p : Option I → ℝ := fun j => j.elim θ (fun i => μ - θ * a i)
  let v : Option I → E := fun j => j.elim x z
  have hpos : ∀ i ∈ (univ : Finset (Option I)), 0 ≤ p i := by
    rintro (_ | i) _
    · exact hθ.le
    · exact step i
  have hone : ∑ i, p i = 1 := by
    rw [Fintype.sum_option]
    change θ + (∑ i, (μ - θ * a i)) = 1
    rw [sum_sub_distrib, hm, ← Finset.mul_sum, ha]
    ring
  have hmem : ∀ i ∈ (univ : Finset (Option I)), v i ∈ V := by
    rintro (_ | i) _
    · exact hx
    · exact hz i
  have hy := hc.sum_mem hpos hone hmem
  have hyπ : π (∑ i, p i • v i) = ∑ i, μ • π (z i) := by
    rw [Fintype.sum_option, map_add, map_sum]
    change π (θ • x) + (∑ i, π ((μ - θ * a i) • z i)) = _
    simp only [map_smul, map_sub, sub_smul, mul_smul, sum_sub_distrib, ← Finset.smul_sum, he]
    abel
  have hl := hb _ hy hyπ
  rw [Fintype.sum_option, map_add, map_sum] at hl
  change 0 ≤ L (θ • x) + ∑ i, L ((μ - θ * a i) • z i) at hl
  simp only [map_smul, ht, mul_zero, sum_const_zero, add_zero, smul_eq_mul] at hl
  exact nonneg_of_mul_nonneg_right hl hθ

/-- The gap in (10) persists under any fixed translation. -/
theorem groups (cH cB H B mP mN : ℝ) (sep : 1 ≤ 2 * (H - B))
    (hp : mP ≤ cB + B) (hn : mN ≤ cH - H) :
    1/2 ≤ cH + H - mP ∨ 1/2 ≤ cB - B - mN := by
  by_cases h : 1/2 ≤ cH + H - mP
  · exact Or.inl h
  · exact Or.inr (by linarith)

/-- Every legal correction must cover the deficit with expensive payments
outside the selected set. The minimum baseline per unit is c. -/
theorem transfer {I : Type*} [Fintype I]
    (p cost out : I → ℝ) (c g deficit : ℝ)
    (hp : ∀ i, 0 ≤ p i) (hg : 0 ≤ g)
    (hc : ∀ i, c + g * out i ≤ cost i)
    (hm : deficit ≤ ∑ i, out i * p i) :
    c * (∑ i, p i) + g * deficit ≤ ∑ i, cost i * p i := by
  apply le_trans (add_le_add le_rfl (mul_le_mul_of_nonneg_left hm hg))
  rw [Finset.mul_sum, Finset.mul_sum, ← sum_add_distrib]
  apply sum_le_sum
  intro i _
  rw [← mul_assoc, ← add_mul]
  exact mul_le_mul_of_nonneg_right (hc i) (hp i)

/-- Bounding a supporting affine form on both ends of a symmetric step
bounds its slope, even with just a lower bound at the center. -/
theorem symmetricStep (err d slope : ℝ) (lo : -err ≤ d)
    (plus : d + slope ≤ err) (minus : d - slope ≤ err) :
    |slope| ≤ 2 * err := by
  rw [abs_le]
  constructor <;> linarith

#print axioms propagate
#print axioms groups
#print axioms transfer
#print axioms symmetricStep

end PayloadParts
