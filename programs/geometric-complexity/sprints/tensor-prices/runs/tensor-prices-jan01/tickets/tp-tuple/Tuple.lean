import Capacity
import Mathlib.Data.Fintype.Sum
import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Conditional on nesting for winners and a cover of the positive deficits.
The ambient word and row sets may be infinite. The input `Capacity` is the
checked Kaibel–Weltge count from om-check-partition (see checks.md). -/
namespace PriceTuple
open SubsetCapacity Finset Module
open scoped Classical
noncomputable section

variable {I X Z C J V : Type} {m t a : ℕ}

/-- A rectangle cover with exact support. -/
def Cover (S : I → C → Prop) (J : Type) : Prop :=
  ∃ (L : J → I → Prop) (R : J → C → Prop), ∀ i c, S i c ↔ ∃ j, L j i ∧ R j c

/-- Each ternary word encodes a disjoint pair. Only the row of the first
word and the column of the second are used in a crossed test. -/
def Tests (S : I → C → Prop) (row : Fin t → Word m → I) (col : Fin t → Word m → C) : Prop :=
  (∀ u s, S (row s u) (col s u)) ∧
  (∀ u v, hits u v = 1 → ∃ s, ¬ S (row s u) (col s v))

theorem pullback {S : I → C → Prop} [Fintype J] (cover : Cover S J)
    {row : Fin t → Word m → I} {col : Fin t → Word m → C} (test : Tests S row col) :
    3^m ≤ Fintype.card J ^ t * 2^m := by
  obtain ⟨L, R, hc⟩ := cover
  let rect (j : Fin t → J) := univ.filter fun u : Word m =>
    ∀ s, L (j s) (row s u) ∧ R (j s) (col s u)
  have hv : ∀ j, Valid (rect j) := by
    intro j u hu v hv hit
    obtain ⟨s, hs⟩ := test.2 u v hit
    exact hs ((hc _ _).mpr ⟨j s, ((mem_filter.mp hu).2 s).1, ((mem_filter.mp hv).2 s).2⟩)
  have hall : ∀ u, ∃ j, u ∈ rect j := by
    intro u
    have h s := (hc _ _).mp (test.1 u s)
    exact ⟨fun s => (h s).choose, mem_filter.mpr ⟨mem_univ _, fun s => (h s).choose_spec⟩⟩
  simpa [Fintype.card_fun] using cover_bound rect hv hall

section Colors
variable [AddCommGroup V] [Module ℝ V]
variable (b : X → V)

def zeros (f : V →ₗ[ℝ] ℝ) : Set X := {x | f (b x) = 0}

def space (f : V →ₗ[ℝ] ℝ) := Submodule.span ℝ (b '' zeros b f)

lemma ker_bound (f : V →ₗ[ℝ] ℝ) : space b f ≤ LinearMap.ker f := by
  apply Submodule.span_le.mpr
  rintro _ ⟨x, hx, rfl⟩
  exact hx

lemma vanishing (f : V →ₗ[ℝ] ℝ) (x : X) : x ∈ zeros b f ↔ b x ∈ space b f :=
  ⟨fun hx => Submodule.subset_span ⟨x, hx, rfl⟩, fun hx => ker_bound b f hx⟩

variable [FiniteDimensional ℝ V]

lemma small {f : V →ₗ[ℝ] ℝ} (hf : f ≠ 0) : finrank ℝ (space b f) < finrank ℝ V := by
  have ne : LinearMap.ker f ≠ ⊤ := mt LinearMap.ker_eq_top.mp hf
  have lt : space b f < ⊤ := lt_of_le_of_lt (ker_bound b f) (lt_top_iff_ne_top.mpr ne)
  simpa using Submodule.finrank_lt_finrank_of_lt lt

lemma same {f g : V →ₗ[ℝ] ℝ}
    (nest : zeros b f ⊆ zeros b g ∨ zeros b g ⊆ zeros b f)
    (eq : finrank ℝ (space b f) = finrank ℝ (space b g)) :
    zeros b f = zeros b g := by
  have e : space b f = space b g := by
    rcases nest with h|h
    · exact Submodule.eq_of_le_of_finrank_eq (Submodule.span_mono (Set.image_mono h)) eq
    · exact (Submodule.eq_of_le_of_finrank_eq (Submodule.span_mono (Set.image_mono h)) eq.symm).symm
  ext x
  rw [vanishing, vanishing, e]

variable (f : I → V →ₗ[ℝ] ℝ) (wins : I → Z → Prop)

/-- The zero pattern of a sum of two nonnegative terms. -/
def active (i : I) (c : X × Z) := f i (b c.1) ≠ 0 ∨ ¬ wins i c.2

theorem joint_cover
    (nonzero : ∀ i, f i ≠ 0)
    (nest : ∀ i k z, wins i z → wins k z →
      zeros b (f i) ⊆ zeros b (f k) ∨ zeros b (f k) ⊆ zeros b (f i))
    (deficits : Cover (fun i z => ¬ wins i z) (Fin a)) :
    Cover (active b f wins) (Fin a ⊕ Fin (finrank ℝ V)) := by
  obtain ⟨L, R, hd⟩ := deficits
  let color (i : I) : Fin (finrank ℝ V) := ⟨finrank ℝ (space b (f i)), small b (nonzero i)⟩
  refine ⟨Sum.elim L (fun j i => color i = j),
    Sum.elim (fun j c => R j c.2)
      (fun j c => ∃ k, color k = j ∧ wins k c.2 ∧ f k (b c.1) ≠ 0), ?_⟩
  intro i c
  constructor
  · intro h
    by_cases w : wins i c.2
    · exact ⟨.inr (color i), rfl, i, rfl, w, h.resolve_right (not_not.mpr w)⟩
    · obtain ⟨j, hl, hr⟩ := (hd i _).mp w
      exact ⟨.inl j, hl, hr⟩
  · rintro ⟨j|j, hl, hr⟩
    · exact Or.inr ((hd _ _).mpr ⟨j, hl, hr⟩)
    · change color i = j at hl
      obtain ⟨k, hk, wk, nk⟩ := hr
      by_cases w : wins i c.2
      · have he : zeros b (f i) = zeros b (f k) :=
          same b (nest _ _ _ w wk) (congrArg Fin.val (hl.trans hk.symm))
        exact Or.inl fun hi => nk (show c.1 ∈ zeros b (f k) from he ▸
          (show c.1 ∈ zeros b (f i) from hi))
      · exact Or.inr w

theorem obstruction
    (nonzero : ∀ i, f i ≠ 0)
    (nest : ∀ i k z, wins i z → wins k z →
      zeros b (f i) ⊆ zeros b (f k) ∨ zeros b (f k) ⊆ zeros b (f i))
    (deficits : Cover (fun i z => ¬ wins i z) (Fin a))
    {row : Fin t → Word m → I} {col : Fin t → Word m → X × Z}
    (test : Tests (active b f wins) row col) :
    3^m ≤ (a + finrank ℝ V)^t * 2^m := by
  simpa using pullback (joint_cover b f wins nonzero nest deficits) test

end Colors
#print axioms obstruction

section Transfer
/-- Emit a rectangle on a new column if any of its representatives carried it. -/
theorem union_cover {D : I → Z → Prop} {S : I → C → Prop} (cov : Cover D J)
    (rep : C → Z → Prop) (trace : ∀ i c, S i c ↔ ∃ z, rep c z ∧ D i z) :
    Cover S J := by
  obtain ⟨L, R, h⟩ := cov
  refine ⟨L, fun j c => ∃ z, rep c z ∧ R j z, ?_⟩
  intro i c
  rw [trace]
  constructor
  · rintro ⟨z, hz, hd⟩
    obtain ⟨j, l, r⟩ := (h _ _).mp hd
    exact ⟨j, l, z, hz, r⟩
  · rintro ⟨j, l, z, hz, r⟩
    exact ⟨z, hz, (h _ _).mpr ⟨j, l, r⟩⟩

theorem at_cost {D : I → Z → Prop} {S : I → C → Prop} (cov : Cover D (Fin a))
    (rep : C → Z → Prop) (trace : ∀ i c, S i c ↔ ∃ z, rep c z ∧ D i z)
    {row : Fin t → Word m → I} {col : Fin t → Word m → C} (test : Tests S row col) :
    3^m ≤ a^t * 2^m := by
  simpa using pullback (union_cover cov rep trace) test

/-- T is the undilated total deficit. H and U are the component
deficit and its dominating point's deficit. The correction ignores
both the word and the other summand. -/
theorem debit {M H U T γ δ ε : ℝ} (hm : 0 ≤ M) (hu : 0 ≤ U)
    (hut : U ≤ H) (ht : H ≤ T) (hg : 0 ≤ γ) (he : 0 ≤ ε) (lt : ε < 1)
    (scale : γ ≤ ε * δ) :
    let S := M + δ * T
    let Y := M + γ * (U + (T - H)) + (δ - γ) * T
    Y + γ * (H - U) = S ∧ Y ≤ S ∧ (1-ε) * S ≤ Y ∧
      (0 < S ↔ 0 < Y) ∧ (T = 0 → Y = M) := by
  dsimp only
  have h0 := mul_nonneg hg (sub_nonneg.mpr hut)
  have hh := (mul_le_mul_of_nonneg_left (show H - U ≤ T by linarith) hg).trans
    (mul_le_mul_of_nonneg_right scale (hu.trans (hut.trans ht)))
  have lo : (1-ε) * (M + δ * T) ≤ M + γ * (U + (T-H)) + (δ-γ) * T := by
    linarith [mul_nonneg he hm]
  refine ⟨by ring, by linarith, lo, ⟨fun hs =>
    (mul_pos (sub_pos.mpr lt) hs).trans_le lo, fun hy => by linarith⟩, ?_⟩
  intro h
  have hz : H = 0 := le_antisymm (ht.trans_eq h) (hu.trans hut)
  have uz : U = 0 := le_antisymm (hut.trans_eq hz) hu
  simp [h, hz, uz]

#print axioms at_cost
#print axioms debit
end Transfer


section Scaling
/-- Reuse one set of row multipliers for the dominated column and the true deficit.
`u` is a dominating point with deficit `U`. The full error is charged to losers. -/
theorem relative {M T U γ δ ε : ℝ} (hm : 0 ≤ M) (hu : 0 ≤ U) (hut : U ≤ T)
    (hg : 0 ≤ γ) (he : 0 ≤ ε) (scale : γ ≤ ε * δ)
    (r c d : Fin a → ℝ)
    (one : ∑ j, r j * c j = M + γ * U)
    (two : ∑ j, r j * d j = T) :
    let S := M + δ * T
    let Y := ∑ j, r j * (c j + δ * d j)
    S ≤ Y ∧ Y ≤ (1 + ε) * S ∧ (T = 0 → Y = M) := by
  have hy : ∑ j, r j * (c j + δ * d j) = (M + γ * U) + δ * T := by
    rw [← one, ← two, Finset.mul_sum, ← Finset.sum_add_distrib]
    exact Finset.sum_congr rfl fun _ _ => by ring
  dsimp only
  rw [hy]
  have low := mul_nonneg hg hu
  have upper := (mul_le_mul_of_nonneg_left hut hg).trans
    (mul_le_mul_of_nonneg_right scale (hu.trans hut))
  refine ⟨by linarith, by linarith [mul_nonneg he hm], ?_⟩
  intro ht
  rw [ht] at hut ⊢
  simp [hu.antisymm' hut]

end Scaling

section Embedding
variable [AddCommGroup V] [Module ℝ V] [Fintype J]

/-- Evaluate a perturbed price on the linear image of a cube.
`w` annihilates the columns and `D` is dual to `L`. -/
theorem reading [DecidableEq J] (w : V →ₗ[ℝ] ℝ) (D : J → V →ₗ[ℝ] ℝ) (L : J → V)
    (hc : ∀ i, w (L i) = 0)
    (dual : ∀ j i, D j (L i) = if j = i then 1 else 0)
    (E z : J → ℝ) {α : ℝ} (ha : α ≠ 0) :
    (w + α • ∑ j, E j • D j) ((-α⁻¹) • ∑ i, z i • L i) =
      -(∑ i, E i * z i) := by
  have eval (i : J) : (w + α • ∑ j, E j • D j) (L i) = α * E i := by
    simp [LinearMap.sum_apply, hc, dual, smul_eq_mul]
  rw [map_smul, map_sum]
  simp only [map_smul, eval, smul_eq_mul, Finset.mul_sum, ← Finset.sum_neg_distrib]
  exact sum_congr rfl fun i _ => by
    calc
      _ = -(α⁻¹ * α) * (E i * z i) := by ring
      _ = _ := by rw [inv_mul_cancel₀ ha, neg_one_mul]

/-- A binary point beats each distinct point of the entire box under its sign objective. -/
theorem binary_exposes (b z : J → ℝ) (bin : ∀ i, b i = 0 ∨ b i = 1)
    (box : ∀ i, 0 ≤ z i ∧ z i ≤ 1) (diff : z ≠ b) :
    (∑ i, (2 * b i - 1) * z i) < ∑ i, (2 * b i - 1) * b i := by
  obtain ⟨k, hk⟩ := Function.ne_iff.mp diff
  apply sum_lt_sum
  · intro i _
    rcases bin i with h|h <;> rw [h] <;> linarith [box i]
  · refine ⟨k, mem_univ _, ?_⟩
    rcases bin k with h|h
    · have hl := lt_of_le_of_ne (box k).1 (h ▸ hk.symm)
      rw [h]
      linarith
    · have hl := lt_of_le_of_ne (box k).2 (h ▸ hk)
      rw [h]
      linarith

end Embedding

#print axioms relative
#print axioms reading
#print axioms binary_exposes

end
end PriceTuple
