import Dictionary
import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.LinearAlgebra.LinearIndependent.Lemmas
import Mathlib.Tactic.Linarith

namespace SignedDictionary
open Finset QuadraticTag SignDensity ShiftCharacters
noncomputable section
variable {P C Ω : Type} [Fintype P] [DecidableEq P] [Fintype C] [LinearOrder C]
  [Fintype Ω] [DecidableEq Ω]

omit [Fintype C] in
theorem separate {w v : Row P C} (h : w ≠ v) : ∃ t, walsh w t ≠ walsh v t := by
  by_contra! hall
  have first (u : Row P C) (p : P) (k : C) : walsh u (left p k) = bit (u.1 p) k := by
    unfold walsh pair left
    dsimp only
    rw [inner]
    by_cases hh : k ∈ u.1 p <;> simp [vec, bit, hh, pm, F]
  have second (u : Row P C) (p : P) (k : C) : walsh u (right p k) = bit (u.2 p) k := by
    unfold walsh pair right
    dsimp only
    rw [inner]
    by_cases hh : k ∈ u.2 p <;> simp [vec, bit, hh, pm, F]
  apply h
  apply Prod.ext
  · funext p
    ext k
    have e := hall (left p k)
    rw [first, first] at e
    by_cases h₁ : k ∈ w.1 p <;> by_cases h₂ : k ∈ v.1 p <;>
      norm_num [bit, h₁, h₂] at e ⊢
  · funext p
    ext k
    have e := hall (right p k)
    rw [second, second] at e
    by_cases h₁ : k ∈ w.2 p <;> by_cases h₂ : k ∈ v.2 p <;>
      norm_num [bit, h₁, h₂] at e ⊢

theorem orthogonal (w v : Row P C) :
    ∑ h, walsh w h * walsh v h =
    if w = v then (Fintype.card (G P C) : ℝ) else 0 := by
  by_cases hw : w = v
  · subst v
    have sign (h : G P C) : walsh w h * walsh w h = 1 := by
      unfold walsh pm
      split <;> norm_num
    simp [sign]
  rw [if_neg hw]
  obtain ⟨t, ht⟩ := separate hw
  have opp : walsh w t * walsh v t = -1 := by
    unfold walsh pm at *
    split_ifs at * <;> norm_num at *
  have eq : (∑ h, walsh w h * walsh v h) =
      -(∑ h, walsh w h * walsh v h) := by
    calc
      _ = ∑ h, -(walsh w (h+t) * walsh v (h+t)) := by
        apply sum_congr rfl
        intro h _
        calc
          _ = walsh w (h+t) * walsh w t * (walsh v (h+t) * walsh v t) := by
            rw [← translate, ← translate]
          _ = walsh w (h+t) * walsh v (h+t) * (walsh w t * walsh v t) := by ring
          _ = _ := by rw [opp]; ring
      _ = _ := by
        rw [sum_neg_distrib]
        exact congrArg Neg.neg (Equiv.sum_comp (Equiv.addRight t) (fun h => walsh w h * walsh v h))
  linarith

def column (w : Ω → Row P C) (h : G P C) := fun i => walsh (w i) h

theorem span (w : Ω → Row P C) (inj : Function.Injective w) :
    Submodule.span ℝ (Set.range (column w)) = ⊤ := by
  rw [eq_top_iff]
  intro g _
  let D := (Fintype.card (G P C) : ℝ)
  have nz : D ≠ 0 := by
    unfold D
    exact_mod_cast Fintype.card_ne_zero (α := G P C)
  have rep : g = ∑ i, ∑ h, (g i / D * walsh (w i) h) • column w h := by
    funext j
    simp only [sum_apply, Pi.smul_apply, smul_eq_mul, column, mul_assoc, ← mul_sum,
      orthogonal, inj.eq_iff, mul_ite, mul_zero, sum_ite_eq', mem_univ, if_true]
    exact (div_mul_cancel₀ (g j) nz).symm
  rw [rep]
  apply Submodule.sum_mem
  intro i _
  apply Submodule.sum_mem
  intro h _
  exact Submodule.smul_mem _ _ (Submodule.subset_span (Set.mem_range_self _))

theorem minor (w : Ω → Row P C) (inj : Function.Injective w) :
    ∃ (J : Ω → G P C) (B : Ω → Ω → ℝ), Function.Injective J ∧
      ∀ j s, ∑ i, B j i * walsh (w i) (J s) = if j = s then 1 else 0 := by
  classical
  obtain ⟨κ, a, ha, sp, ind⟩ := exists_linearIndependent' ℝ (column w)
  letI := Fintype.ofInjective a ha
  rw [span w inj] at sp
  let b := Basis.mk ind sp.ge
  have size : Fintype.card Ω = Fintype.card κ :=
    (Module.finrank_pi ℝ).symm.trans (Module.finrank_eq_card_basis b)
  let e := Fintype.equivOfCardEq size
  let unit (i : Ω) : Ω → ℝ := fun j => if i = j then 1 else 0
  refine ⟨a ∘ e, fun j i => b.coord (e j) (unit i), ha.comp e.injective, ?_⟩
  intro j s
  have rep : b (e s) = ∑ i, walsh (w i) (a (e s)) • unit i := by
    funext t
    simp [unit, b, column]
  calc
    _ = b.coord (e j) (b (e s)) := by
      rw [rep, map_sum]
      apply sum_congr rfl
      intro i _
      rw [map_smul, smul_eq_mul, mul_comm]
      rfl
    _ = _ := by simp [Basis.coord_apply, Finsupp.single_apply, eq_comm]

#print axioms orthogonal
#print axioms span
#print axioms minor
end
end SignedDictionary
