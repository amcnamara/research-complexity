import Mathlib.Data.Matrix.Mul
import Mathlib.Topology.Instances.Real.Lemmas
import Mathlib.Tactic.Ring

namespace MixedPrice
open Matrix

def fixedSign {W : Type*} (g : W → ℝ) (D : Set W) : Prop :=
  (∀ w ∈ D, 0 < g w) ∨ (∀ w ∈ D, g w < 0) ∨ (∀ w ∈ D, g w = 0)

/-- Apply to every gap composed with each fixed translation, including zero.
The open subset can have gates that vanish identically. -/
theorem stabilize {W K : Type*} [TopologicalSpace W] (g : K → W → ℝ)
    (cont : ∀ k, Continuous (g k)) (D : Set W) (op : IsOpen D) (ne : D.Nonempty)
    (I : Finset K) :
    ∃ E ⊆ D, IsOpen E ∧ E.Nonempty ∧ ∀ k ∈ I, fixedSign (g k) E := by
  classical
  induction I using Finset.induction_on with
  | empty => exact ⟨D, Set.Subset.rfl, op, ne, by simp⟩
  | @insert k I _ ih =>
    obtain ⟨E, sub, ok, nonempty, old⟩ := ih
    suffices ∃ F ⊆ E, IsOpen F ∧ F.Nonempty ∧ fixedSign (g k) F by
      obtain ⟨F, le, openF, neF, sig⟩ := this
      refine ⟨F, le.trans sub, openF, neF, ?_⟩
      intro j hj
      rcases Finset.mem_insert.mp hj with rfl | hj
      · exact sig
      rcases old j hj with h | h | h
      · exact .inl fun w hw => h w (le hw)
      · exact .inr (.inl fun w hw => h w (le hw))
      · exact .inr (.inr fun w hw => h w (le hw))
    by_cases pos : ∃ w ∈ E, 0 < g k w
    · obtain ⟨w, hw, h⟩ := pos
      exact ⟨E ∩ {u | 0 < g k u}, Set.inter_subset_left,
        ok.inter (isOpen_lt continuous_const (cont k)), ⟨w, hw, h⟩,
        .inl fun _ hu => hu.2⟩
    by_cases neg : ∃ w ∈ E, g k w < 0
    · obtain ⟨w, hw, h⟩ := neg
      exact ⟨E ∩ {u | g k u < 0}, Set.inter_subset_left,
        ok.inter (isOpen_lt (cont k) continuous_const), ⟨w, hw, h⟩,
        .inr (.inl fun _ hu => hu.2)⟩
    refine ⟨E, Set.Subset.rfl, ok, nonempty, .inr (.inr ?_)⟩
    intro w hw
    exact le_antisymm (le_of_not_gt fun h => pos ⟨w, hw, h⟩)
      (le_of_not_gt fun h => neg ⟨w, hw, h⟩)

variable {G : Type*} [Fintype G]

private theorem move (a b c : G → ℝ) : (a * b) ⬝ᵥ c = a ⬝ᵥ (b * c) :=
  Finset.sum_congr rfl fun _ _ => mul_assoc _ _ _

/-- Evaluate arbitrary hinge slopes h by a single fixed dual certificate.
The residual is zero for slopes consistent with the price branches. -/
theorem residual (N : Matrix G G ℝ) (raw a o u h : G → ℝ)
    (dual : a = o + Nᵀ *ᵥ (a * u)) :
    o ⬝ᵥ h = (a * u) ⬝ᵥ raw + a ⬝ᵥ (h - u * (raw + N *ᵥ h)) := by
  calc
    _ = (a - Nᵀ *ᵥ (a * u)) ⬝ᵥ h := by rw [sub_eq_of_eq_add dual]
    _ = _ := by
      rw [sub_dotProduct, mulVec_transpose, ← dotProduct_mulVec, dotProduct_sub,
        ← move, dotProduct_add]
      ring

/-- Raw is one input column, l the output's direct derivative. S and P
are gap slopes before and after moving the price. Multiplication of
vectors is pointwise. The two primal systems use the same raw column. -/
theorem change (N : Matrix G G ℝ) (raw a o t u S P : G → ℝ) (l : ℝ)
    (base : S = raw + N *ᵥ (t * S)) (price : P = raw + N *ᵥ (u * P))
    (dual : a = o + Nᵀ *ᵥ (a * u)) :
    (l + o ⬝ᵥ (u * P)) - (l + o ⬝ᵥ (t * S)) = (a * (u - t)) ⬝ᵥ S := by
  rw [residual N raw a o u (u * P) dual, residual N raw a o u (t * S) dual,
    ← price, ← base, sub_self, dotProduct_zero, add_zero, add_sub_add_left_eq_sub,
    ← sub_mul, ← neg_sub u t, neg_mul, dotProduct_neg, move a (u - t) S]
  ring

#print axioms stabilize
#print axioms residual
#print axioms change
end MixedPrice
