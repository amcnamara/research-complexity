import Mathlib.Data.Sym.Card
import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset

namespace PackedRegister
open Finset

/-- A symmetric family probed on a common frame. The good tests may
    be a finite spanning set or a generic set containing the frame. -/
theorem compression {W V I : Type} [Fintype I] [AddCommGroup W] [Module ℝ W]
    [FiniteDimensional ℝ W] (entry : V → V → W →ₗ[ℝ] ℝ)
    (symm : ∀ x y, entry x y = entry y x)
    (b : I → V) (good : V → Prop) (hb : ∀ i, good (b i))
    (read : ∀ x, good x → ∀ w, (∀ i, entry x (b i) w = 0) → ∀ y, entry x y w = 0)
    (sep : ∀ w, (∀ x, good x → ∀ y, entry x y w = 0) → w = 0) :
    Module.finrank ℝ W ≤ Nat.choose (Fintype.card I + 1) 2 := by
  classical
  let obs : Sym2 I → W →ₗ[ℝ] ℝ :=
    Sym2.lift ⟨fun i j => entry (b i) (b j), fun _ _ => symm _ _⟩
  let f : W →ₗ[ℝ] (Sym2 I → ℝ) := LinearMap.pi obs
  have hf : Function.Injective f := by
    apply (injective_iff_map_eq_zero f).mpr
    intro w hw
    have h : ∀ i j, entry (b i) (b j) w = 0 :=
      fun i j => congrFun hw s(i,j)
    refine sep w (fun x hx => read x hx w (fun i => ?_))
    rw [symm]
    exact read (b i) (hb i) w (h i) x
  have h := LinearMap.finrank_le_finrank_of_injective hf
  rwa [Module.finrank_pi, Sym2.card] at h

/-- Use one actual trial. Incidences may include any overlap,
    provided their weight is at most one at each physical label. -/
theorem oneTrial {J T G : Type} [Fintype J] [Fintype T] [Nonempty T] [Fintype G]
    (wt : J → G → ℝ) (gone : T → G → ℝ) (target : J → ℝ)
    (cap : ∀ g, (∑ j, wt j g) ≤ 1) (nn : ∀ t g, 0 ≤ gone t g)
    (credit : ∀ j, (Fintype.card T : ℝ) * target j ≤
      ∑ t, ∑ g, wt j g * gone t g) :
    ∃ t, (∑ j, target j) ≤ ∑ g, gone t g := by
  by_contra! h
  have below : (∑ t, ∑ g, gone t g) < ∑ _ : T, ∑ j, target j :=
    sum_lt_sum_of_nonempty univ_nonempty fun t _ => h t
  have above : (∑ _ : T, ∑ j, target j) ≤ ∑ t, ∑ g, gone t g := by
    rw [sum_const, card_univ, nsmul_eq_mul, mul_sum]
    refine (sum_le_sum (fun j _ => credit j)).trans ?_
    rw [sum_comm]
    refine sum_le_sum fun t _ => ?_
    rw [sum_comm]
    refine sum_le_sum fun g _ => ?_
    rw [← sum_mul]
    exact mul_le_of_le_one_left (nn t g) (cap g)
  exact (not_lt.mpr above) below

#print axioms compression
#print axioms oneTrial
end PackedRegister
