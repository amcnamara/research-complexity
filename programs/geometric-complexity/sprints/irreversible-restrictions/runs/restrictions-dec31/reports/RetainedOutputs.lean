import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas

namespace RetainedOutputs
open Module Submodule

-- Restrict the graph of the positive part to the finite span of all
-- functions used in the comparison. It need not be total on this span.
variable {E : Type*} [AddCommGroup E] [Module ℝ E]

inductive Generated (H : E → E → Prop) (R : Submodule ℝ E) : Submodule ℝ E → Prop
  | raw : Generated H R R
  | step {V} (earlier : Generated H R V) {x y : E} (hx : x ∈ V) (hy : H x y) :
      Generated H R (V ⊔ span ℝ {y})

variable {H : E → E → Prop} {R U X K Z : Submodule ℝ E}

noncomputable def gain (R V : Submodule ℝ E) := finrank ℝ V - finrank ℝ R

theorem base (g : Generated H R U) : R ≤ U := by
  induction g with
  | raw => exact le_rfl
  | step _ _ _ ih => exact le_sup_of_le_left ih

theorem join (g : Generated H R U) (f : Generated H R X) :
    Generated H R (U ⊔ X) := by
  induction f with
  | raw => rwa [sup_eq_left.mpr (base g)]
  | step _ hx hy ih =>
    rw [← sup_assoc]
    exact .step ih (Submodule.mem_sup_right hx) hy

variable [FiniteDimensional ℝ E]

-- Every dimension is attained in generation order, even with dependencies.
theorem part (g : Generated H R U) (p : ℕ) (hp : p ≤ gain R U) :
    ∃ V, Generated H R V ∧ V ≤ U ∧ gain R V = p := by
  induction g with
  | raw => exact ⟨R, .raw, le_rfl, by unfold gain at *; omega⟩
  | @step V prev x y hx hy ih =>
    by_cases h : p ≤ gain R V
    · obtain ⟨P, gP, sub, eq⟩ := ih h
      exact ⟨P, gP, le_sup_of_le_left sub, eq⟩
    refine ⟨_, .step prev hx hy, le_rfl, ?_⟩
    have a := V.finrank_sup_add_finrank_inf_eq (span ℝ {y})
    have b : finrank ℝ (span ℝ {y}) ≤ 1 := finrank_span_le_card ({y} : Set E)
    unfold gain at *
    omega

-- The first premise comes from the simultaneous obstruction on the patch.
def Requires (H : E → E → Prop) (R U K : Submodule ℝ E) (k : ℕ) : Prop :=
  ∀ Y, Generated H R Y → U ≤ Y → K ≤ Y → k ≤ gain U Y

theorem lower {k : ℕ} (req : Requires H R U K k)
    (g : Generated H R U) (f : Generated H R X) (target : K ≤ X) :
    gain R (X ⊓ U) + k ≤ gain R X := by
  have a := req _ (join g f) le_sup_left (le_sup_of_le_right target)
  have b := U.finrank_sup_add_finrank_inf_eq X
  rw [inf_comm] at b
  have c := finrank_mono (show R ≤ X ⊓ U from le_inf (base f) (base g))
  have d := finrank_mono (show U ≤ U ⊔ X from le_sup_left)
  have e := finrank_mono (show X ⊓ U ≤ X from inf_le_left)
  unfold gain at *
  omega

-- With a matching raw construction, the freely chosen overlap is exact.
theorem attain {k p : ℕ} (req : Requires H R U K k)
    (g : Generated H R U) (hp : p ≤ gain R U)
    (z : Generated H R Z) (target : K ≤ Z) (cost : gain R Z ≤ k) :
    ∃ X, Generated H R X ∧ K ≤ X ∧ gain R (X ⊓ U) = p ∧ gain R X = p + k := by
  obtain ⟨P, gp, pu, eq⟩ := part g p hp
  have f := join gp z
  have t : K ≤ P ⊔ Z := le_sup_of_le_right target
  refine ⟨_, f, t, ?_⟩
  have a := lower req g f t
  have b := finrank_mono (show P ≤ (P ⊔ Z) ⊓ U from le_inf le_sup_left pu)
  have c := P.finrank_sup_add_finrank_inf_eq Z
  have d := finrank_mono (show R ≤ P ⊓ Z from le_inf (base gp) (base z))
  unfold gain at *
  omega

theorem budget {s p q C : ℕ} (hp : p ≤ s) :
    (p + 2*q ≤ C ↔ s + 2*q - C ≤ s - p) := by omega

-- Choose h upper nodes in descendant-first order. Each has at most three
-- direct bottom children. The remaining places can be filled with bottoms.
theorem counts {r j s : ℕ} (large : 120 ≤ r) (tree : 3*j = 2*r+1)
    (low : 2*r ≤ 5*s) (high : s ≤ r/2) :
    let h := s/4
    h ≤ r-j ∧ 3*h ≤ s-h ∧ 1 ≤ s-h ∧ s-h ≤ j ∧
      2*(j-(s-h)+1) + r/8 ≤ r + r/2 ∧
      r + r/2 + r/60 ≤ 2*(j-(s-h)+s) := by
  dsimp
  omega

#print axioms base
#print axioms join
#print axioms part
#print axioms lower
#print axioms attain
#print axioms budget
#print axioms counts
end RetainedOutputs
