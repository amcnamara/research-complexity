import Mathlib.LinearAlgebra.Dual.Lemmas
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/- For one weak comparison cone, encode the entire maximizing set by
   a small subset of row indices. No interior or genericity hypothesis. -/
namespace TiedRows

variable {V I : Type} [AddCommGroup V] [Module ℝ V] [Fintype I]
variable (row : I → Module.Dual ℝ V)

def feasible (x : V) : Prop := ∀ i, 0 ≤ row i x

/-- Every linear gap nonnegative on the cone propagates its zeros in
    the direction of increasing tight sets. -/
theorem propagate (x y : V) (hx : feasible row x) (hy : feasible row y)
    (ht : ∀ i, row i x = 0 → row i y = 0)
    (gap : Module.Dual ℝ V) (valid : ∀ z, feasible row z → 0 ≤ gap z)
    (hz : gap x = 0) : gap y = 0 := by
  classical
  have step : ∃ r : ℝ, 0 < r ∧ feasible row (x - r • y) := by
    let s := Finset.univ.filter fun i => 0 < row i y
    by_cases hs : s.Nonempty
    · obtain ⟨i, hi, hmin⟩ := s.exists_min_image (fun j => row j x / row j y) hs
      have hp : 0 < row i y := (Finset.mem_filter.mp hi).2
      have hq : 0 < row i x := (hx i).lt_of_ne fun e => hp.ne (ht i e.symm).symm
      refine ⟨_, div_pos hq hp, ?_⟩
      intro j
      rw [map_sub, map_smul, smul_eq_mul, sub_nonneg]
      rcases (hy j).eq_or_lt with he | hj
      · rw [← he, mul_zero]
        exact hx j
      exact (le_div_iff₀ hj).mp (hmin j (Finset.mem_filter.mpr ⟨Finset.mem_univ _, hj⟩))
    · refine ⟨1, one_pos, ?_⟩
      intro j
      have he : row j y ≤ 0 := le_of_not_gt fun hj =>
        hs ⟨j, Finset.mem_filter.mpr ⟨Finset.mem_univ _, hj⟩⟩
      rw [map_sub, one_smul, sub_nonneg]
      exact he.trans (hx j)
  obtain ⟨r, hr, h⟩ := step
  have hn := valid _ h
  rw [map_sub, hz, map_smul, smul_eq_mul, sub_nonneg] at hn
  exact le_antisymm (le_of_not_gt fun hpos => not_le_of_gt (mul_pos hr hpos) hn) (valid _ hy)

variable [FiniteDimensional ℝ V]

/-- Choose indices, not a basis in an unrelated representation. -/
theorem compress (x : V) :
    ∃ s : Finset I, s.card ≤ Module.finrank ℝ V ∧
      (∀ i ∈ s, row i x = 0) ∧
      ∀ y : V, (∀ i ∈ s, row i y = 0) → ∀ i, row i x = 0 → row i y = 0 := by
  classical
  let v : {i // row i x = 0} → Module.Dual ℝ V := fun i => row i.val
  obtain ⟨κ, a, ha, he, hlin⟩ := exists_linearIndependent' ℝ v
  letI := Fintype.ofInjective a ha
  let f : κ → I := fun k => (a k).val
  refine ⟨Finset.univ.image f, ?_, ?_, ?_⟩
  · apply Finset.card_image_le.trans
    rw [Finset.card_univ, ← Subspace.dual_finrank_eq (K := ℝ) (V := V)]
    exact hlin.fintype_card_le_finrank
  · intro i hi
    obtain ⟨k, _, rfl⟩ := Finset.mem_image.mp hi
    exact (a k).property
  · intro y hy i hi
    have hm : row i ∈ Submodule.span ℝ (Set.range (v ∘ a)) := by
      rw [he]
      exact Submodule.subset_span ⟨⟨i, hi⟩, rfl⟩
    refine Submodule.span_induction (p := fun l _ => l y = 0) ?_ ?_ ?_ ?_ hm
    · rintro _ ⟨k, rfl⟩
      exact hy (f k) (Finset.mem_image.mpr ⟨k, Finset.mem_univ _, rfl⟩)
    · rfl
    · intro l m _ _ hl hm'
      simp [hl, hm']
    · intro c l _ hl
      simp [hl]

/-- For a fixed linear readout on this cone, two inputs assigned the
    same subset have exactly the same tight target linear forms. -/
theorem encode (out : Module.Dual ℝ V) :
    ∃ code : V → Finset I, (∀ x, (code x).card ≤ Module.finrank ℝ V) ∧
      ∀ x y, feasible row x → feasible row y → code x = code y →
      ∀ p : Module.Dual ℝ V, (∀ z, feasible row z → p z ≤ out z) →
      (p x = out x ↔ p y = out y) := by
  choose code size tight recover using compress row
  refine ⟨code, size, ?_⟩
  intro x y hx hy he p hp
  have hgap : ∀ z, feasible row z → 0 ≤ (out - p) z :=
    fun z hz => sub_nonneg.mpr (hp z hz)
  have hxy := propagate row x y hx hy (recover x y (he.symm ▸ tight y)) (out - p) hgap
  have hyx := propagate row y x hy hx (recover y x (he ▸ tight x)) (out - p) hgap
  simp only [LinearMap.sub_apply, sub_eq_zero] at hxy hyx
  exact ⟨fun h => (hxy h.symm).symm, fun h => (hyx h.symm).symm⟩

#print axioms propagate
#print axioms compress
#print axioms encode

end TiedRows
