import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open Finset Real

namespace MixedKernel

variable {E F G : Type*} [AddCommGroup E] [Module ℝ E]
  [AddCommGroup F] [Module ℝ F] [AddCommGroup G] [Module ℝ G]

/-- Lift observations on the complement through the residual space.
Subtracting the lift leaves the decoder unchanged and shortens K. -/
theorem shorten (K : Submodule ℝ E) (outside : E →ₗ[ℝ] F) (V : E →ₗ[ℝ] G)
    (hz : K ≤ LinearMap.ker V) :
    ∃ f : F →ₗ[ℝ] E, (∀ y, f y ∈ K) ∧
      (∀ z, V (z - f (outside z)) = V z) ∧
      (∀ z ∈ K, z - f (outside z) ∈ K ⊓ LinearMap.ker outside) ∧
      (∀ z ∈ K ⊓ LinearMap.ker outside, z - f (outside z) = z) := by
  let L := outside.comp K.subtype
  obtain ⟨g, hg⟩ := L.rangeRestrict.exists_rightInverse_of_surjective L.range_rangeRestrict
  obtain ⟨h, hh⟩ := g.exists_extend
  refine ⟨K.subtype.comp h, fun y => (h y).property, ?_, ?_, ?_⟩
  · intro z
    rw [map_sub, sub_eq_self]
    exact LinearMap.mem_ker.mp (hz (h (outside z)).property)
  · intro z hK
    refine ⟨K.sub_mem hK (h (outside z)).property, LinearMap.mem_ker.mpr ?_⟩
    let u : K := ⟨z, hK⟩
    change outside (z - K.subtype (h (L.rangeRestrict u : F))) = 0
    rw [map_sub, sub_eq_zero, show h (L.rangeRestrict u : F) = g (L.rangeRestrict u)
      from LinearMap.congr_fun hh (L.rangeRestrict u)]
    exact (congrArg (fun t : LinearMap.range L => (t : F))
      (LinearMap.congr_fun hg (L.rangeRestrict u))).symm
  · intro z hz'
    rw [LinearMap.mem_ker.mp hz'.2, map_zero, sub_zero]

variable {α β : Type*} [Fintype α] [Fintype β]

/-- In the shortened quotient, separate affine interpolation implies
the mixed differences are bilinear. The origin terms cancel explicitly. -/
theorem two_banks {X Y : Type*} (x0 : X) (y0 : Y)
    (a : α → X) (b : β → Y) (u : X → α → ℝ) (v : Y → β → ℝ)
    (f : X → Y → E)
    (hx : ∀ x y, f x y = f x0 y + ∑ i, u x i • (f (a i) y - f x0 y))
    (hy : ∀ x y, f x y = f x y0 + ∑ j, v y j • (f x (b j) - f x y0))
    (x x' : X) (y y' : Y) :
    (f x y - f x' y) - (f x y' - f x' y') =
      ∑ i, ∑ j, ((u x i - u x' i) * (v y j - v y' j)) •
        ((f (a i) (b j) - f (a i) y0) - (f x0 (b j) - f x0 y0)) := by
  have dx (w : Y) : f x w - f x' w =
      ∑ i, (u x i - u x' i) • (f (a i) w - f x0 w) := by
    conv_lhs => rw [hx x w, hx x' w]
    simp_rw [sub_smul, sum_sub_distrib, add_sub_add_left_eq_sub]
  have dy (w : X) : f w y - f w y' =
      ∑ j, (v y j - v y' j) • (f w (b j) - f w y0) := by
    conv_lhs => rw [hy w y, hy w y']
    simp_rw [sub_smul, sum_sub_distrib, add_sub_add_left_eq_sub]
  rw [dx, dx, ← sum_sub_distrib]
  refine sum_congr rfl fun i _ => ?_
  rw [← smul_sub, sub_sub_sub_comm, dy, dy, ← sum_sub_distrib, smul_sum]
  exact sum_congr rfl fun j _ => by rw [← smul_sub, mul_smul]

/-- Count leading positions only inside one space H. For (16) use
the leading positions of each intersection, a subset of both lists. -/
theorem hub {ι J : Type*} [DecidableEq ι] (A : Finset J) (H : Finset ι)
    (B : J → Finset ι) (d : ℕ)
    (mult : ∀ i ∈ H, (A.filter (fun j => i ∈ B j)).card ≤ d) :
    ∑ j ∈ A, (H ∩ B j).card ≤ d * H.card := by
  calc
    _ = ∑ j ∈ A, ∑ i ∈ H, if i ∈ B j then 1 else 0 := by
      refine sum_congr rfl fun j _ => ?_
      simp [sum_ite_mem]
    _ = ∑ i ∈ H, (A.filter (fun j => i ∈ B j)).card := by
      rw [sum_comm]
      refine sum_congr rfl fun i _ => ?_
      rw [← sum_filter]
      simp
    _ ≤ ∑ _i ∈ H, d := sum_le_sum mult
    _ = d * H.card := by simp [mul_comm]

#print axioms MixedKernel.shorten
#print axioms MixedKernel.two_banks
#print axioms MixedKernel.hub
end MixedKernel
