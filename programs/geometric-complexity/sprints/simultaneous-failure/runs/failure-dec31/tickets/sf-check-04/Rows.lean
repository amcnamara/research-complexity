import Mathlib.LinearAlgebra.Dual.Defs
import Mathlib.Analysis.SpecialFunctions.Log.Base
import Mathlib.Algebra.Order.BigOperators.Group.Finset

/-! Two end steps of the review. All columns share the one space E
selected by a row for that history. After counting we need only marginal
moment bounds for the maxima, allowing arbitrary dependence across rows. -/

namespace ResidualCheck
open Finset
open scoped Classical
noncomputable section

variable {C A : Type*} [Fintype A]

def ev (E : Submodule ℝ (C → ℝ)) (c : C) : Module.Dual ℝ E :=
  (LinearMap.proj (R := ℝ) (φ := fun _ : C => ℝ) c).domRestrict E

def readingsOn (E : Submodule ℝ (C → ℝ)) (I : Set C) :=
  Submodule.span ℝ (ev E '' I)

/-- I contains all surviving columns, O j the parent columns of label j.
S collects labels charged to this physical row at its unique step. -/
theorem counted (E : Submodule ℝ (C → ℝ)) (g : C → ℝ) (hg : g ∈ E)
    (I : Set C) (O : A → Set C) (S : Finset A)
    (hz : ∀ c ∈ I, g c = 0) (ha : ∀ j ∈ S, ∃ c ∈ O j, g c ≠ 0) :
    S.card ≤ (univ.filter (fun j => ¬ readingsOn E (O j) ≤ readingsOn E I)).card := by
  let f : Module.Dual ℝ E →ₗ[ℝ] ℝ := LinearMap.applyₗ ⟨g, hg⟩
  have kill : readingsOn E I ≤ LinearMap.ker f := by
    apply Submodule.span_le.mpr
    rintro _ ⟨c, hc, rfl⟩
    exact LinearMap.mem_ker.mpr (hz c hc)
  apply card_le_card
  intro j hj
  refine mem_filter.mpr ⟨mem_univ _, ?_⟩
  intro h
  obtain ⟨c, hc, hn⟩ := ha j hj
  have mem : ev E c ∈ readingsOn E (O j) := Submodule.subset_span ⟨c, hc, rfl⟩
  exact hn (LinearMap.mem_ker.mp (kill (h mem)))

variable {Ω B : Type*} [Nonempty Ω] [Fintype Ω] [Fintype B]

/-- N counts labels charged to a row in one history. M maximizes over
the fixed systems and all times on that history. Pay r per selector. -/
theorem aggregate (p t m r : ℝ) (d : B → ℝ) (L : B → ℕ)
    (N M : Ω → B → ℕ)
    (history : ∀ w, p*t*m ≤ p*r + ∑ i, (N w i : ℝ))
    (cap : ∀ w i, (N w i : ℝ) ≤ p)
    (witness : ∀ w i, N w i ≤ M w i)
    (menu : ∀ i, ∑ w, (M w i : ℝ) ≤
      (Fintype.card Ω : ℝ) * (25 * d i + 12 * Real.logb 2 (L i))) :
    p*t*m ≤ p*r + ∑ i, min p (25 * d i + 12 * Real.logb 2 (L i)) := by
  have k : 0 < (Fintype.card Ω : ℝ) := by exact_mod_cast Fintype.card_pos
  have row (i : B) : ∑ w, (N w i : ℝ) ≤
      (Fintype.card Ω : ℝ) * min p (25 * d i + 12 * Real.logb 2 (L i)) := by
    rw [mul_min_of_nonneg _ _ k.le]
    apply le_min
    · simpa using sum_le_sum (s := univ) fun w _ => cap w i
    · exact le_trans (sum_le_sum fun w _ => Nat.cast_le.mpr (witness w i)) (menu i)
  have h := sum_le_sum (s := univ) fun w _ => history w
  rw [sum_add_distrib, sum_const, sum_const, card_univ,
    nsmul_eq_mul, nsmul_eq_mul, sum_comm] at h
  apply le_of_mul_le_mul_left _ k
  rw [mul_add, mul_sum]
  exact h.trans (add_le_add le_rfl (sum_le_sum fun i _ => row i))

#print axioms ResidualCheck.counted
#print axioms ResidualCheck.aggregate

end
end ResidualCheck
