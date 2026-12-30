import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Tactic.Linarith

/-! No action on columns or on their exceptional parts is assumed. -/
namespace PriceTransport
open Finset

section Symmetry
variable {G L J W : Type*} [Group G] [MulAction G L] [MulAction G J] [MulAction G W]

/-- The even pointwise fixer of the support fixes the slot.
An extra odd symmetry can repair parity only after the ordered
placement of the support has been matched. -/
theorem transport (parity : G → Bool)
    (cancel : ∀ g h, parity h = parity g → parity (h⁻¹ * g) = parity 1)
    (a : J → W → ℝ) (equiv : ∀ g : G, ∀ j w, a (g • j) (g • w) = a j w)
    (j : J) (w : W) (S : Set L)
    (fix : ∀ g : G, parity g = parity 1 → (∀ i ∈ S, g • i = i) → g • j = j)
    (g h τ : G) (hw : h • w = w) (tw : τ • w = w)
    (same : ∀ i ∈ S, h • i = g • i) (free : ∀ i ∈ S, τ • (g • i) = g • i)
    (odd : parity (τ*h) = !(parity h)) :
    a (g • j) w = a j w := by
  have step (k : G) (kw : k • w = w) (agree : ∀ i ∈ S, k • i = g • i)
      (sgn : parity k = parity g) : a (g • j) w = a j w := by
    have f : (k⁻¹ * g) • j = j := by
      apply fix _ (cancel g k sgn)
      intro i hi
      rw [mul_smul, ← agree i hi, inv_smul_smul]
    have eq : g • j = k • j := by
      have q := congrArg (fun x => k • x) f
      simpa only [mul_smul, smul_inv_smul] using q
    rw [eq]
    exact (congrArg (a (k • j)) kw).symm.trans (equiv k j w)
  by_cases p : parity h = parity g
  · exact step h hw same p
  · apply step (τ*h)
    · rw [mul_smul, hw, tw]
    · intro i hi
      rw [mul_smul, same i hi, free i hi]
    · rw [odd]
      revert p
      cases parity h <;> cases parity g <;> decide

end Symmetry

section Columns
variable {C J : Type*} [Fintype C] [Fintype J]

noncomputable def change (d z : C → ℝ) := ∑ c, d c * z c

/-- At a base price each coordinate vanishes individually on all
tied columns, before taking any signed combination. -/
theorem tight (a : J → ℝ) (z : J → C → ℝ) (F d : C → ℝ)
    (ha : ∀ j, 0 ≤ a j) (hz : ∀ j c, 0 ≤ z j c) (hf : ∀ c, 0 ≤ F c)
    (tie : ∀ c, (∑ j, a j * z j c) + F c = 0) (j : J) :
    a j * change d (z j) = 0 := by
  classical
  have zero (c : C) : a j * z j c = 0 := by
    have nn (i : J) := mul_nonneg (ha i) (hz i c)
    have h : a j * z j c ≤ ∑ i, a i * z i c :=
      single_le_sum (f := fun i => a i * z i c) (fun i _ => nn i) (mem_univ _)
    linarith only [h, tie c, hf c, nn j]
  simp only [change, mul_sum, mul_left_comm (a j) (d _), zero, mul_zero, sum_const_zero]

/-- At a translated price only the slack equality is needed. -/
theorem homogeneous (a : J → ℝ) (z : J → C → ℝ) (F d y : C → ℝ) (h : ℝ)
    (slack : ∀ c, h - y c = (∑ j, a j * z j c) + F c)
    (constants : ∑ c, d c = 0) (kernel : change d F = 0) :
    change d y + ∑ j, a j * change d (z j) = 0 := by
  have eq : ∑ c, d c * (h - y c) = ∑ c, d c * ((∑ j, a j * z j c) + F c) :=
    sum_congr rfl (fun c _ => congrArg (d c * ·) (slack c))
  simp only [mul_sub, mul_add, sum_sub_distrib, sum_add_distrib, ← sum_mul, constants,
    zero_mul, zero_sub] at eq
  have switch : ∑ c, d c * (∑ j, a j * z j c) = ∑ j, a j * change d (z j) := by
    simp only [change, mul_sum, mul_left_comm (d _) (a _)]
    exact sum_comm
  rw [switch, show (∑ c, d c * F c) = 0 from kernel, add_zero] at eq
  unfold change
  unfold change at eq
  linarith only [eq]

end Columns

#print axioms transport
#print axioms tight
#print axioms homogeneous

end PriceTransport
