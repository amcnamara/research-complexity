import Mathlib.Data.ZMod.Basic
import Mathlib.Algebra.Module.LinearMap.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.NormNum

namespace SpanImages

abbrev Bit := ZMod 2

variable {V W : Type} [AddCommGroup V] [Module Bit V] [AddCommGroup W] [Module Bit W]

/-- A whole image of a hyperplane is indistinguishable from the full image
    exactly when a kernel direction changes the normal. -/
theorem collapse (f : V →ₗ[Bit] Bit) (π : V →ₗ[Bit] W) (τ : V) (hit : f τ = 1) :
    π '' {x | f x = 0} = Set.range π ↔ ∃ z, π z = 0 ∧ f z = 1 := by
  constructor
  · intro eq
    have h : π τ ∈ π '' {x | f x = 0} := eq.symm ▸ Set.mem_range_self τ
    obtain ⟨x, hx, hx'⟩ := h
    change f x = 0 at hx
    exact ⟨τ - x, by rw [map_sub, hx', sub_self], by rw [map_sub, hit, hx, sub_zero]⟩
  · rintro ⟨z, hz, hz'⟩
    apply Set.Subset.antisymm
    · rintro _ ⟨x, _, rfl⟩
      exact Set.mem_range_self x
    · rintro _ ⟨x, rfl⟩
      refine ⟨x - f x • z, ?_, ?_⟩
      · change f (x - f x • z) = 0
        rw [map_sub, map_smul, hz', smul_eq_mul, mul_one, sub_self]
      · rw [map_sub, map_smul, hz, smul_zero, sub_zero]

/-- Kernel generators obtained by adding multiples of the target. The
    unique choice of the list of bits that the normal kills. -/
theorem shifts {I : Type} (f : V →ₗ[Bit] Bit) (τ : V) (hit : f τ = 1)
    (a : I → V) (b : I → Bit) :
    (∀ i, f (a i - b i • τ) = 0) ↔ b = fun i => f (a i) := by
  simp only [map_sub, map_smul, hit, smul_eq_mul, mul_one, sub_eq_zero]
  exact ⟨fun h => funext fun i => (h i).symm, fun h i => (congrFun h i).symm⟩

/-- A witness on arbitrary fresh labels is forced on all identity ports.
    The application includes every zero identity in S, and extending S
    by any one identity of nonzero normal contains an original basis. -/
theorem forced {I J : Type} (A : J → W) (ι : I → J) (f : I → Bit)
    (S : Set J) (accept : Set J → Prop)
    (kept : ∀ i, f i = 0 → ι i ∈ S)
    (extend : ∀ i, f i ≠ 0 → accept (insert (ι i) S))
    (g : W →ₗ[Bit] Bit) (vanish : ∀ j ∈ S, g (A j) = 0)
    (sound : ∀ T, accept T → ∃ j ∈ T, g (A j) ≠ 0) :
    (fun i => g (A (ι i))) = f := by
  have unique : ∀ a b : Bit, a ≠ 0 → b ≠ 0 → a = b := by decide
  funext i
  by_cases h : f i = 0
  · exact (vanish _ (kept i h)).trans h.symm
  · obtain ⟨j, hj, hj'⟩ := sound _ (extend i h)
    rcases hj with rfl | hj
    · exact unique _ _ hj' h
    · exact False.elim (hj' (vanish j hj))

/-- Charge the first discrepancy on a reference path. No independence
    between queries, samples or different responses is assumed. -/
theorem cover {I J : Type} [Fintype I] [Fintype J] (p : I → ℚ)
    (nonneg : ∀ i, 0 ≤ p i) (event : I → J → Prop) [DecidableRel event]
    (cost : J → ℚ) (covered : ∀ i, ∃ j, event i j)
    (bound : ∀ j, (∑ i, if event i j then p i else 0) ≤ cost j) :
    ∑ i, p i ≤ ∑ j, cost j := by
  calc
    ∑ i, p i ≤ ∑ i, ∑ j, if event i j then p i else 0 := by
      apply Finset.sum_le_sum
      intro i _
      obtain ⟨j, hj⟩ := covered i
      have h := Finset.single_le_sum (f := fun k => if event i k then p i else 0)
        (fun k (_ : k ∈ Finset.univ) => by dsimp only; split; exact nonneg i; exact le_rfl)
        (Finset.mem_univ j)
      simpa only [if_pos hj] using h
    _ = ∑ j, ∑ i, if event i j then p i else 0 := Finset.sum_comm
    _ ≤ _ := Finset.sum_le_sum fun j _ => bound j

#print axioms collapse
#print axioms shifts
#print axioms forced
#print axioms cover
end SpanImages
