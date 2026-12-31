import Mathlib.LinearAlgebra.Vandermonde
import Mathlib.Combinatorics.SetFamily.Shatter
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/-! Conditional row masks in the supplier obstruction. Each offset is
arbitrary, including dependence on every bit outside the selected rows. -/
namespace ApexMenus
open Finset Matrix

variable {r : ℕ}

/-- On rows in s use the difference row D. Else choose A or A - D. -/
def mixed (A D : Matrix (Fin r) (Fin r) ℝ) (s z : Finset (Fin r)) :
    Matrix (Fin r) (Fin r) ℝ :=
  Matrix.of fun i => if i ∈ s then D i else if i ∈ z then A i - D i else A i

theorem all_masks_singular (A D : Matrix (Fin r) (Fin r) ℝ)
    (h : ∀ z, (mixed A D ∅ z).det = 0) : D.det = 0 := by
  have aux (s : Finset (Fin r)) : ∀ z, (mixed A D s z).det = 0 := by
    induction s using Finset.induction_on with
    | empty => exact h
    | @insert i s hi ih =>
      intro z
      let M := mixed A D s z
      have first : M.updateRow i (A i) = mixed A D s (z.erase i) := by
        ext j l
        by_cases hj : j = i
        · subst j
          simp [mixed, hi]
        · simp [updateRow_apply, M, mixed, hj]
      have second : M.updateRow i (A i - D i) = mixed A D s (insert i z) := by
        ext j l
        by_cases hj : j = i
        · subst j
          simp [mixed, hi]
        · simp [updateRow_apply, M, mixed, hj]
      have third : M.updateRow i (D i) = mixed A D (insert i s) z := by
        ext j l
        by_cases hj : j = i
        · subst j
          simp [mixed]
        · simp [updateRow_apply, M, mixed, hj]
      have eq := M.det_updateRow_add i (A i - D i) (D i)
      rw [sub_add_cancel, first, second, third, ih, ih, zero_add] at eq
      exact eq.symm
  have hu : mixed A D univ ∅ = D := by ext i j; simp [mixed]
  rw [← hu]
  exact aux _ _

variable {ι : Type} [DecidableEq ι]

/-- Every r-row minor of every mask in the family vanishes. -/
def defective (A : ι → Fin r → ℝ) (t : ι → ℝ) (z : Finset ι) : Prop :=
  ∀ e : Fin r ↪ ι,
    (Matrix.of (fun i : Fin r => if e i ∈ z then
      A (e i) - (vandermonde (t ∘ e)) i else A (e i))).det = 0

theorem not_shattered (A : ι → Fin r → ℝ) (t : ι → ℝ) (ht : Function.Injective t)
    (bad : Finset (Finset ι)) (hb : ∀ z ∈ bad, defective A t z)
    {s : Finset ι} (hs : bad.Shatters s) : s.card < r := by
  by_contra! h
  obtain ⟨u, hu, hcard⟩ := exists_subset_card_eq h
  have sh := Finset.Shatters.mono_right hu hs
  let eq := (Finset.equivFinOfCardEq hcard).symm
  let e : Fin r ↪ ι := ⟨fun i => (eq i).val, Subtype.val_injective.comp eq.injective⟩
  have he (i) : e i ∈ u := (eq i).property
  apply (det_vandermonde_ne_zero_iff.mpr (ht.comp e.injective))
  apply all_masks_singular (Matrix.of (fun i => A (e i)))
  intro y
  have sub : y.image e ⊆ u := by
    intro j hj
    obtain ⟨i, _, rfl⟩ := mem_image.mp hj
    exact he i
  obtain ⟨z, hz, trace⟩ := sh sub
  have mem (i) : e i ∈ z ↔ i ∈ y := by
    have hmem : e i ∈ u ∩ z ↔ e i ∈ y.image e := by rw [trace]
    simpa [he i, mem_image, e.injective.eq_iff] using hmem
  have sing := hb z hz e
  simpa [mixed, mem, Function.comp_def] using sing

theorem weighted_count {a : ℕ} (ha : a ≤ r) :
    (∑ j ∈ Iic a, (16*r).choose j) ≤ 2^(10*r) := by
  have aux : 4^(15*r) * (∑ j ∈ Iic a, (16*r).choose j) ≤ (1+4)^(16*r) := by
    rw [Finset.mul_sum, add_pow]
    simp only [one_pow, one_mul, Nat.cast_id]
    apply le_trans _ (sum_le_sum_of_subset_of_nonneg
      (s := Iic a) (t := range (16*r+1))
      (by intro j hj; rw [mem_range]; have := mem_Iic.mp hj; omega)
      (fun _ _ _ => Nat.zero_le _))
    apply sum_le_sum
    intro j hj
    have := mem_Iic.mp hj
    exact Nat.mul_le_mul_right _ (Nat.pow_le_pow_right (by decide) (by omega))
  have top : (1+4 : ℕ)^(16*r) ≤ 4^(15*r) * 2^(10*r) := by
    rw [pow_mul, pow_mul, pow_mul, ← mul_pow]
    exact Nat.pow_le_pow_left (by decide) _
  exact Nat.le_of_mul_le_mul_left (aux.trans top) (by positivity)

/-- A fixed set of 16r pivot rows eliminates at most 2^(-6r) of the masks
after the other bits have been fixed, without assumptions on the offsets. -/
theorem conditional_count [Fintype ι] (hc : Fintype.card ι = 16*r)
    (A : ι → Fin r → ℝ) (t : ι → ℝ) (ht : Function.Injective t)
    (bad : Finset (Finset ι)) (hb : ∀ z ∈ bad, defective A t z) :
    bad.card ≤ 2^(10*r) := by
  have ha : bad.vcDim ≤ r := by
    apply Finset.sup_le
    intro s hs
    exact (not_shattered A t ht bad hb (mem_shatterer.mp hs)).le
  have h := (card_le_card_shatterer bad).trans card_shatterer_le_sum_vcDim
  rw [hc] at h
  exact h.trans (weighted_count ha)

variable {Ω σ : Type} [Fintype σ] [DecidableEq σ] [DecidableEq Ω]

/-- For one projected space, split each full mask into the conditioning
bits and the selected 16r coordinates. The split only needs to be injective. -/
theorem one_space (bad : Finset Ω) (rest : Ω → σ)
    (bits : Ω → Finset (Fin (16*r)))
    (inj : Function.Injective (fun z => (rest z, bits z)))
    (A : σ → Fin (16*r) → Fin r → ℝ) (t : Fin (16*r) → ℝ)
    (ht : Function.Injective t)
    (hb : ∀ z ∈ bad, defective (A (rest z)) t (bits z)) :
    bad.card ≤ Fintype.card σ * 2^(10*r) := by
  let block (u : σ) := bad.filter (fun z => rest z = u)
  have small (u : σ) : (block u).card ≤ 2^(10*r) := by
    have step : ∀ b ∈ (block u).image bits, defective (A u) t b := by
      intro b h
      obtain ⟨z, hz, rfl⟩ := mem_image.mp h
      obtain ⟨hmem, he⟩ := mem_filter.mp hz
      rw [← he]
      exact hb z hmem
    refine le_trans ?_ (conditional_count (Fintype.card_fin _) (A u) t ht _ step)
    apply card_le_card_of_injOn bits (fun z hz => mem_image_of_mem _ hz)
    intro x hx y hy he
    exact inj (Prod.ext ((mem_filter.mp hx).2.trans (mem_filter.mp hy).2.symm) he)
  have cover : bad ⊆ univ.biUnion block := by
    intro z hz
    exact mem_biUnion.mpr ⟨rest z, mem_univ _, mem_filter.mpr ⟨hz, rfl⟩⟩
  have total := (card_le_card cover).trans (card_biUnion_le.trans
    (sum_le_sum (fun u _ => small u)))
  simpa using total

/-- Different spaces may use different sets of pivot coordinates. Their
common ambient set has size equal to the number of full tail masks. -/
theorem simultaneous [Fintype Ω] {K J : ℕ} (hr : 0 < r)
    (hcount : Fintype.card Ω = K * 2^(16*r))
    (hJ : J < 2^(6*r)) (bad : Fin J → Finset Ω)
    (hb : ∀ v, (bad v).card ≤ K * 2^(10*r)) (empty : Ω) :
    ∃ z : Ω, z ≠ empty ∧ ∀ v, z ∉ bad v := by
  have cap : (univ.biUnion bad).card ≤ J * (K * 2^(10*r)) := by
    have h := (card_biUnion_le (s := univ) (t := bad)).trans (sum_le_sum (fun v _ => hb v))
    simpa using h
  have pos : 0 < K := by
    apply Nat.pos_of_ne_zero
    intro hz
    have hn := Fintype.card_pos_iff.mpr (show Nonempty Ω from ⟨empty⟩)
    simp [hcount, hz] at hn
  have big : 2 ≤ K * 2^(10*r) := by
    have hh : 2^1 ≤ (2:ℕ)^(10*r) := Nat.pow_le_pow_right (by decide) (by omega)
    exact le_trans (by simpa using hh) (Nat.le_mul_of_pos_left _ pos)
  have eq : K * 2^(16*r) = 2^(6*r) * (K * 2^(10*r)) := by
    rw [show 16*r = 6*r + 10*r by omega, pow_add]
    ac_rfl
  have hsize : J * (K * 2^(10*r)) + 1 < Fintype.card Ω := by
    rw [hcount, eq]
    have h := Nat.mul_le_mul_right (K * 2^(10*r)) (show J+1 ≤ 2^(6*r) by omega)
    rw [Nat.add_mul, one_mul] at h
    omega
  apply Classical.byContradiction
  intro hnone
  have sub : (univ : Finset Ω) ⊆ insert empty (univ.biUnion bad) := by
    intro z _
    by_cases he : z = empty
    · exact mem_insert.mpr (.inl he)
    · refine mem_insert.mpr (.inr ?_)
      apply Classical.byContradiction
      intro hn
      exact hnone ⟨z, he, fun v hv => hn (mem_biUnion.mpr ⟨v, mem_univ _, hv⟩)⟩
  have h := (card_le_card sub).trans (card_insert_le _ _)
  rw [card_univ] at h
  omega

/-- Column dependence of the projected rows is enough to make all
square minors vanish. Rows are indexed by the selected coordinates. -/
def kernel (A : ι → Fin r → ℝ) (t : ι → ℝ) (z : Finset ι) : Prop :=
  ∃ c : Fin r → ℝ, c ≠ 0 ∧ ∀ i,
    dotProduct (if i ∈ z then A i - (fun j : Fin r => t i ^ (j : ℕ)) else A i) c = 0

theorem defect_of_kernel {A : ι → Fin r → ℝ} {t : ι → ℝ} {z : Finset ι}
    (h : kernel A t z) : defective A t z := by
  obtain ⟨c, hc, rel⟩ := h
  intro e
  apply Classical.byContradiction
  intro hn
  apply hc
  apply Matrix.eq_zero_of_mulVec_eq_zero hn
  exact funext fun i => rel (e i)

/-- End-to-end finite count starting at the projected row formula. -/
theorem avoid [Fintype Ω] {J : ℕ} (hr : 0 < r)
    (hcount : Fintype.card Ω = Fintype.card σ * 2^(16*r))
    (hJ : J < 2^(6*r)) (bad : Fin J → Finset Ω)
    (rest : Fin J → Ω → σ) (bits : Fin J → Ω → Finset (Fin (16*r)))
    (inj : ∀ v, Function.Injective (fun z => (rest v z, bits v z)))
    (A : Fin J → σ → Fin (16*r) → Fin r → ℝ) (t : Fin J → Fin (16*r) → ℝ)
    (ht : ∀ v, Function.Injective (t v))
    (hk : ∀ v, ∀ z ∈ bad v, kernel (A v (rest v z)) (t v) (bits v z))
    (empty : Ω) : ∃ z : Ω, z ≠ empty ∧ ∀ v, z ∉ bad v := by
  apply simultaneous hr hcount hJ bad _ empty
  intro v
  exact one_space _ _ _ (inj v) (A v) (t v) (ht v)
    (fun z hz => defect_of_kernel (hk v z hz))

/-- The geometrical part supplies the single-sector property on the chosen face. -/
theorem count_entries {H : ℕ} (serves : Fin H → Finset (Fin r) → Prop)
    (cover : ∀ v, ∃ i, serves i v)
    (unique : ∀ i v w, serves i v → serves i w → v = w) :
    2^r ≤ H := by
  choose idx h using cover
  have hinj : Function.Injective idx := by
    intro v w he
    exact unique (idx w) v w (he ▸ h v) (h w)
  simpa using Fintype.card_le_of_injective idx hinj

#print axioms all_masks_singular
#print axioms not_shattered
#print axioms weighted_count
#print axioms conditional_count
#print axioms one_space
#print axioms simultaneous
#print axioms defect_of_kernel
#print axioms avoid
#print axioms count_entries
end ApexMenus
