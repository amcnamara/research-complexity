import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas

/-! Physical slack labels, coordinate faces, and common pivot readings.
All outputs in the rank calculation are linear on differences. -/

namespace PairCharge
open Module
noncomputable section

variable {ι Γ : Type*} (g : ι → Γ) (L : Submodule ℝ (ι → ℝ))

/-- Directions respecting a coordinate mask. -/
def keep (I : Set ι) : Submodule ℝ (ι → ℝ) where
  carrier := {x | x ∈ L ∧ ∀ i, i ∉ I → x i = 0}
  zero_mem' := ⟨L.zero_mem, fun _ _ => rfl⟩
  add_mem' := by
    rintro x y ⟨hx, ax⟩ ⟨hy, ay⟩
    exact ⟨L.add_mem hx hy, fun i hi => by simp [ax i hi, ay i hi]⟩
  smul_mem' := by
    rintro c x ⟨hx, ax⟩
    exact ⟨L.smul_mem c hx, fun i hi => by simp [ax i hi]⟩

def part (j : Γ) := keep L {i | g i = j}

variable [Fintype Γ]

/-- Only the moves carried by single parts are summed. -/
def assemble : ((j : Γ) → part g L j) →ₗ[ℝ] (ι → ℝ) where
  toFun z := ∑ j, (z j).val
  map_add' := by intros; simp [Finset.sum_add_distrib]
  map_smul' := by intros; simp [Finset.smul_sum]

theorem read (z : (j : Γ) → part g L j) (i : ι) :
    assemble g L z i = (z (g i)).val i := by
  change (∑ j, (z j).val) i = _
  rw [Finset.sum_apply]
  exact Fintype.sum_eq_single (g i) fun j hj => (z j).property.2 i (Ne.symm hj)

theorem injective : Function.Injective (assemble g L) := by
  intro x y h
  funext j
  apply Subtype.ext
  funext i
  by_cases he : g i = j
  · subst j
    rw [← read, ← read, h]
  · exact ((x j).property.2 i he).trans ((y j).property.2 i he).symm

theorem inside : LinearMap.range (assemble g L) ≤ L := by
  rintro _ ⟨x, rfl⟩
  exact L.sum_mem fun j _ => (x j).property.1

/-- A sum that vanishes off I already vanishes there part by part. -/
theorem inherit (I : Set ι) :
    keep L I ⊓ LinearMap.range (assemble g L) ≤
      LinearMap.range (assemble g (keep L I)) := by
  rintro _ ⟨hy, z, rfl⟩
  have hz (j : Γ) : (z j).val ∈ keep L I := by
    refine ⟨(z j).property.1, fun i hi => ?_⟩
    by_cases he : g i = j
    · subst j
      rw [← read]
      exact hy.2 i hi
    · exact (z j).property.2 i he
  exact ⟨fun j => ⟨(z j).val, hz j, (z j).property.2⟩, rfl⟩

variable [Fintype ι]

def cost : ℕ := finrank ℝ L - ∑ j, finrank ℝ (part g L j)

theorem partDim : finrank ℝ (LinearMap.range (assemble g L)) =
    ∑ j, finrank ℝ (part g L j) := by
  rw [← (LinearEquiv.ofInjective (assemble g L) (injective g L)).finrank_eq,
    finrank_pi_fintype]

/-- The physical charge does not increase on any coordinate face. -/
theorem monotone (I : Set ι) : cost g (keep L I) ≤ cost g L := by
  have hu : keep L I ⊔ LinearMap.range (assemble g L) ≤ L :=
    sup_le (fun _ h => h.1) (inside g L)
  have a := Submodule.finrank_mono hu
  have b := Submodule.finrank_mono (inherit g L I)
  have c := (keep L I).finrank_sup_add_finrank_inf_eq (LinearMap.range (assemble g L))
  unfold cost
  rw [← partDim, ← partDim]
  omega

variable {E : Type*} [AddCommGroup E] [Module ℝ E]

/-- Once the one-group images avoid W, the full rank on a face mapping
into W is charged to the original physical labels. -/
theorem charge (I : Set ι) (P : (ι → ℝ) →ₗ[ℝ] E) (W : Submodule ℝ E)
    (face : ∀ z ∈ keep L I, P z ∈ W)
    (avoid : ∀ j, ∀ z ∈ part g L j, P z ∈ W → P z = 0) :
    finrank ℝ ((keep L I).map P) ≤ cost g (keep L I) ∧
      cost g (keep L I) ≤ cost g L := by
  refine ⟨?_, monotone g L I⟩
  let F := P.domRestrict (keep L I)
  have van : ∀ x : (j : Γ) → part g (keep L I) j,
      F (Submodule.inclusion (inside g (keep L I)) (assemble g (keep L I) |>.rangeRestrict x)) = 0 := by
    intro x
    change P (∑ j, (x j).val) = 0
    rw [map_sum]
    exact Finset.sum_eq_zero fun j _ => avoid j _ ⟨(x j).property.1.1, (x j).property.2⟩
      (face _ (x j).property.1)
  let h := Submodule.inclusion (inside g (keep L I))
  let incl : LinearMap.range (assemble g (keep L I)) →ₗ[ℝ] LinearMap.ker F :=
    h.codRestrict _ (by
      rintro ⟨_, x, rfl⟩
      exact LinearMap.mem_ker.mpr (van x))
  have hinj : Function.Injective incl := by
    intro x y hxy
    apply Subtype.ext
    exact congrArg (fun u : LinearMap.ker F => u.val.val) hxy
  have d := LinearMap.finrank_le_finrank_of_injective hinj
  rw [partDim] at d
  have r := F.finrank_range_add_finrank_ker
  rw [LinearMap.range_domRestrict] at r
  unfold cost
  omega

#print axioms monotone
#print axioms charge

end
end PairCharge

namespace PairCharge

open Finset

variable {C B S : Type*} [Fintype C] [Fintype S]

/-- One right choice and p+1 pivots from distinct left batches. Each
pivot is indexed by a column, a batch, and the position in that batch. -/
theorem pivots (A : Finset (C × B × S)) (p : ℕ)
    (many : Fintype.card C * Fintype.card S * p < A.card) :
    ∃ (c : C) (f : Fin (p+1) → B) (s : Fin (p+1) → S),
      Function.Injective f ∧ ∀ i, (c, f i, s i) ∈ A := by
  classical
  let T (c : C) := A.filter fun a => a.1 = c
  have big : ∃ c, Fintype.card S * p < (T c).card := by
    by_contra! h
    have ht : A.card = ∑ c, (T c).card :=
      card_eq_sum_card_fiberwise (f := Prod.fst) (fun _ _ => mem_univ _)
    apply (not_le_of_gt many)
    rw [ht]
    exact (sum_le_sum (fun c _ => h c)).trans (by simp [Nat.mul_assoc])
  obtain ⟨c, hc⟩ := big
  let J := (T c).image fun a => a.2.1
  have bound : (T c).card ≤ (J ×ˢ (univ : Finset S)).card := by
    apply card_le_card_of_injOn Prod.snd
    · exact fun a ha => mk_mem_product (mem_image_of_mem _ ha) (mem_univ _)
    · intro a ha b hb hab
      exact Prod.ext ((mem_filter.mp ha).2.trans (mem_filter.mp hb).2.symm) hab
  rw [card_product, card_univ, Nat.mul_comm] at bound
  have hj : p + 1 ≤ J.card := by
    by_contra! h
    exact (not_le_of_gt hc) (bound.trans (Nat.mul_le_mul_left _ (Nat.le_of_lt_succ h)))
  obtain ⟨D, hD, hcard⟩ := exists_subset_card_eq hj
  let e := (Fintype.equivFinOfCardEq ((Fintype.card_coe D).trans hcard)).symm
  have sel (i : Fin (p+1)) : ∃ s : S, (c, (e i).val, s) ∈ A := by
    obtain ⟨⟨c', b, s⟩, ha, hb⟩ := mem_image.mp (hD (e i).property)
    obtain ⟨ha', he⟩ := mem_filter.mp ha
    change c' = c at he
    change b = (e i).val at hb
    rw [← he, ← hb]
    exact ⟨s, ha'⟩
  choose s hs using sel
  exact ⟨c, fun i => (e i).val, s, fun _ _ h => e.injective (Subtype.ext h), hs⟩

variable {E : Type*} [AddCommGroup E] [Module ℝ E] {p : ℕ}

/-- In pivot coordinates, the same affine translation works for
every input and every point of the negative face. -/
theorem translated (u : Fin p → E) (readout : Fin p → E →ₗ[ℝ] ℝ)
    (identity : ∀ i j, readout i (u j) = if j = i then 1 else 0)
    (Q : Set E) (q : E) (fixed : ∀ v ∈ Q, ∀ i, readout i (v - q) = 0)
    (v : E) (hv : v ∈ Q) (x : Fin p → ℝ) (i : Fin p) :
    readout i ((∑ j, x j • u j) + v) = x i + readout i q := by
  have same := fixed v hv i
  rw [map_sub, sub_eq_zero] at same
  rw [map_add, map_sum, same]
  congr 1
  rw [Fintype.sum_eq_single i]
  · simp [identity]
  · intro j h
    simp [identity, h]

#print axioms pivots
#print axioms translated
end PairCharge
