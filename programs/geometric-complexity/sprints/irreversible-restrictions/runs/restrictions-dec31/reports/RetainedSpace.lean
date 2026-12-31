import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Tactic.Linarith

namespace RetainedSpace
open Module Submodule

variable {E F : Type*} [AddCommGroup E] [Module ℝ E] [AddCommGroup F] [Module ℝ F]

-- Take E to be the space of signal functions, op the positive part.
inductive Generated (op : E → E) (L : Submodule ℝ E) : Submodule ℝ E → Prop
  | raw : Generated op L L
  | step {U} (earlier : Generated op L U) {x : E} (hx : x ∈ U) :
      Generated op L (U ⊔ span ℝ {op x})

variable {op : E → E} {L U V W : Submodule ℝ E}

theorem base_le (p : Generated op L U) : L ≤ U := by
  induction p with
  | raw => exact le_rfl
  | step _ _ ih => exact le_sup_of_le_left ih

theorem append (p : Generated op L U) (q : Generated op L V) :
    Generated op L (U ⊔ V) := by
  induction q with
  | raw => rwa [sup_eq_left.mpr (base_le p)]
  | step _ hx ih =>
    rw [← sup_assoc]
    exact .step ih (Submodule.mem_sup_right hx)

theorem largest (op : E → E) [FiniteDimensional ℝ W] (h : L ≤ W) :
    ∃ Z, Generated op L Z ∧ Z ≤ W ∧
      ∀ V, Generated op L V → V ≤ W → V ≤ Z := by
  classical
  let P (n : ℕ) := ∃ Z, Generated op L Z ∧ Z ≤ W ∧ finrank ℝ Z = n
  have hb : P (finrank ℝ L) := ⟨L, .raw, h, rfl⟩
  obtain ⟨Z, hz, hzw, hs⟩ := Nat.findGreatest_spec (finrank_mono h) hb
  refine ⟨Z, hz, hzw, ?_⟩
  intro A ha haw
  have hsup : Z ⊔ A ≤ W := sup_le hzw haw
  have q : P (finrank ℝ ↥(Z ⊔ A)) := ⟨_, append hz ha, hsup, rfl⟩
  have hdim : finrank ℝ ↥(Z ⊔ A) ≤ finrank ℝ Z := by
    rw [hs]
    exact Nat.le_findGreatest (finrank_mono hsup) q
  letI := finiteDimensional_of_le hsup
  exact sup_eq_left.mp (eq_of_le_of_finrank_le le_sup_left hdim).symm

-- A state forbidding even a single new reading inside U + W contains
-- every space generated within W, independently of the order.
theorem contains (closed : ∀ x ∈ U, op x ∈ U ⊔ W → op x ∈ U)
    (base : L ≤ U) (p : Generated op L V) (incl : V ≤ W) : V ≤ U := by
  induction p with
  | raw => exact base
  | @step S _ x hx ih =>
    have hs := ih (le_trans le_sup_left incl)
    apply sup_le hs
    apply (span_singleton_le_iff_mem _ _).mpr
    exact closed x (hs hx) (Submodule.mem_sup_right (incl (Submodule.mem_sup_right (subset_span (Set.mem_singleton _)))))

theorem splitRank (f : E →ₗ[ℝ] F) (A : Submodule ℝ E) [FiniteDimensional ℝ A] :
    finrank ℝ (A.map f) + finrank ℝ ↥(A ⊓ LinearMap.ker f) = finrank ℝ A := by
  have h := (f.domRestrict A).finrank_range_add_finrank_ker
  rw [LinearMap.range_domRestrict, LinearMap.ker_domRestrict,
      ← finrank_map_subtype_eq A, map_comap_subtype] at h
  exact h

-- g bounds the cost of an exact derivative from below. This works even
-- when the new computation does not keep V and changes every gap.
theorem overlap (f : E →ₗ[ℝ] F) (U V : Submodule ℝ E)
    [FiniteDimensional ℝ U] [FiniteDimensional ℝ V]
    (g : ℕ) (required : g ≤ finrank ℝ (U.map f)) :
    g + finrank ℝ ↥(U ⊓ V) ≤ finrank ℝ U + finrank ℝ (V.map f) := by
  have hm : (U ⊓ V).map f ≤ V.map f := map_mono inf_le_right
  have hk : (U ⊓ V) ⊓ LinearMap.ker f ≤ U ⊓ LinearMap.ker f :=
    inf_le_inf inf_le_left le_rfl
  have a := finrank_mono hm
  have b := finrank_mono hk
  have c := splitRank f (U ⊓ V)
  have d := splitRank f U
  omega

theorem loss (g w z c b u j : ℕ) (rank : g + j ≤ u + w)
    (budget : u ≤ z + c + b) : g ≤ (z - j) + w + c + b := by omega

#print axioms base_le
#print axioms append
#print axioms largest
#print axioms contains
#print axioms splitRank
#print axioms overlap
#print axioms loss
end RetainedSpace
