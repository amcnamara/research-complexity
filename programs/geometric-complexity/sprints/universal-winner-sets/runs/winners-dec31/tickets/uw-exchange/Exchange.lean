import Mathlib.Data.Real.Basic
import Mathlib.Tactic.NormNum
import Mathlib.Algebra.BigOperators.Field
import Mathlib.Analysis.Convex.Combination
import Mathlib.Tactic.Linarith

/-!
Exchange limits. The exposed-face identity is used on the neighboring prices
only. Condition 'liftMin' is the polyhedral multiplier statement for a slice.
The second part works after subtracting the vector of coordinate minima.
-/

namespace Exchange

section Fiber

variable {I Z : Type*}

def leastAt (A : Z → Set (I → ℝ)) (i : I) (z : Z) (x : I → ℝ) : Prop :=
  x ∈ A z ∧ ∀ y ∈ A z, x i ≤ y i

def exposed (A : Z → Set (I → ℝ)) (i : I) (η : Z → ℝ) (z : Z) (x : I → ℝ) : Prop :=
  x ∈ A z ∧ ∀ t, ∀ y ∈ A t, η t - y i ≤ η z - x i

def liftMin (A : Z → Set (I → ℝ)) (L : Set (Z → ℝ)) : Prop :=
  ∀ i z x, leastAt A i z x → ∃ η ∈ L, exposed A i η z x

lemma exposed.least {A : Z → Set (I → ℝ)} {i : I} {η : Z → ℝ} {z : Z} {x : I → ℝ}
    (h : exposed A i η z x) : leastAt A i z x := by
  exact ⟨h.1, fun y hy => by linarith only [h.2 z y hy]⟩

/-- The two endpoints may use unrelated transverse multipliers. -/
theorem minTrace (A B : Z → Set (I → ℝ)) (L : Set (Z → ℝ))
    (F : I → Set (I → ℝ)) (ha : liftMin A L) (hb : liftMin B L)
    (test : ∀ i η, η ∈ L → ∀ z x, exposed A i η z x ↔
        ∃ u ∈ F i, ∃ q, exposed B i η z q ∧ x = u + q)
    (i : I) (z : Z) (x : I → ℝ) :
    leastAt A i z x ↔ ∃ u ∈ F i, ∃ q, leastAt B i z q ∧ x = u + q := by
  constructor
  · intro hx
    obtain ⟨η, hη, hw⟩ := ha i z x hx
    obtain ⟨u, hu, q, hq, he⟩ := (test i η hη z x).mp hw
    exact ⟨u, hu, q, hq.least, he⟩
  · rintro ⟨u, hu, q, hq, he⟩
    obtain ⟨η, hη, hw⟩ := hb i z q hq
    exact ((test i η hη z x).mpr ⟨u, hu, q, hw, he⟩).least

end Fiber

section Corner

variable {I : Type*} [Fintype I] [DecidableEq I]

def layer (t : ℝ) : Set (I → ℝ) := {x | (∀ i, 0 ≤ x i) ∧ ∑ i, x i = t}

def tip (j : I) (t : ℝ) : I → ℝ := fun i => if i = j then t else 0

def expected (B : Set (I → ℝ)) : Set (I → ℝ) :=
  {x | ∃ u ∈ layer 1, ∃ q ∈ B, x = u + q}

lemma tip_mem (j : I) {t : ℝ} (ht : 0 ≤ t) : tip j t ∈ layer t := by
  refine ⟨fun i => ?_, ?_⟩
  · by_cases h : i = j <;> simp [tip, h, ht]
  · simp [tip]

lemma tip_only {j : I} {t : ℝ} {x : I → ℝ} (h : x ∈ layer t)
    (hz : ∀ i, i ≠ j → x i = 0) : x = tip j t := by
  have he : x j = t := by
    obtain ⟨_, hs⟩ := h
    rw [Finset.sum_eq_single j (fun i _ hi => hz i hi) (by simp)] at hs
    exact hs
  funext i
  by_cases hi : i = j
  · simp [hi, tip, he]
  · simp [tip, hi, hz i hi]

lemma sumTip {B : Set (I → ℝ)} {ρ : ℝ} (hb : B ⊆ layer ρ) (j : I) :
    tip j (1+ρ) ∈ expected B ↔ tip j ρ ∈ B := by
  constructor
  · rintro ⟨u, hu, q, hq, he⟩
    have eq : q = tip j ρ := by
      apply tip_only (hb hq)
      intro i hi
      have h := congrFun he i
      simp [tip, hi] at h
      linarith only [h, hu.1 i, (hb hq).1 i]
    exact eq ▸ hq
  · intro h
    refine ⟨tip j 1, tip_mem j (by norm_num), tip j ρ, h, ?_⟩
    funext i
    by_cases hi : i = j <;> simp [tip, hi]

/-- Knowing only the coordinate-minimum faces suffices to transfer corners. -/
theorem corner [Nontrivial I] {A B : Set (I → ℝ)} {ρ : ℝ} (hb : B ⊆ layer ρ)
    (trace : ∀ (i : I) (x : I → ℝ), x i = 0 → (x ∈ A ↔ x ∈ expected B)) (j : I) :
    tip j (1+ρ) ∈ A ↔ tip j ρ ∈ B := by
  obtain ⟨i, hi⟩ := exists_ne j
  exact (trace i _ (by simp [tip, hi])).trans (sumTip hb j)

lemma layer_of_tips {C : Set (I → ℝ)} {t : ℝ} (ht : 0 < t)
    (hc : C ⊆ layer t) (cv : Convex ℝ C) (corners : ∀ j, tip j t ∈ C) :
    C = layer t := by
  apply Set.Subset.antisymm hc
  intro x hx
  let w : I → ℝ := fun i => x i / t
  have hw : ∀ i ∈ Finset.univ, 0 ≤ w i := fun i _ => div_nonneg (hx.1 i) ht.le
  have hsum : ∑ i, w i = 1 := by
    simp only [w, ← Finset.sum_div, hx.2, div_self ht.ne']
  have h := cv.sum_mem hw hsum (fun j _ => corners j)
  have he : (∑ j, w j • tip j t) = x := by
    funext i
    simp [Finset.sum_apply, Pi.smul_apply, tip, w, mul_ite, div_mul_cancel₀ _ ht.ne']
  rwa [he] at h

omit [DecidableEq I] in
lemma expected_convex {B : Set (I → ℝ)} (hB : Convex ℝ B) : Convex ℝ (expected B) := by
  rintro _ ⟨u, hu, q, hq, rfl⟩ _ ⟨v, hv, p, hp, rfl⟩ a b ha hb hab
  refine ⟨a • u + b • v, ⟨?_, ?_⟩, a • q + b • p, hB hq hp ha hb hab, ?_⟩
  · intro i
    exact add_nonneg (mul_nonneg ha (hu.1 i)) (mul_nonneg hb (hv.1 i))
  · simp [Finset.sum_add_distrib, ← Finset.mul_sum, hu.2, hv.2, hab]
  · rw [smul_add, smul_add, add_add_add_comm]

theorem rigid [Nontrivial I] {A B : Set (I → ℝ)} {ρ : ℝ} (hr : 0 ≤ ρ)
    (ha : A ⊆ layer (1+ρ)) (hb : B ⊆ layer ρ) (ca : Convex ℝ A) (cb : Convex ℝ B)
    (trace : ∀ (i : I) (x : I → ℝ), x i = 0 → (x ∈ A ↔ x ∈ expected B))
    (allTips : ∀ j, tip j ρ ∈ B) : A = expected B := by
  have hs : expected B ⊆ layer (1+ρ) := by
    rintro _ ⟨u, hu, q, hq, rfl⟩
    refine ⟨fun i => add_nonneg (hu.1 i) ((hb hq).1 i), ?_⟩
    simp [Finset.sum_add_distrib, hu.2, (hb hq).2]
  have ht : 0 < 1 + ρ := by linarith
  exact (layer_of_tips ht ha ca (fun j => (corner hb trace j).mpr (allTips j))).trans
    (layer_of_tips ht hs (expected_convex cb) (fun j => (sumTip hb j).mpr (allTips j))).symm

omit [DecidableEq I] in
lemma coord_le {t : ℝ} {x : I → ℝ} (h : x ∈ layer t) (j : I) : x j ≤ t := by
  calc
    x j ≤ ∑ i, x i := Finset.single_le_sum (fun i _ => h.1 i) (Finset.mem_univ j)
    _ = t := h.2

lemma below {t : ℝ} {x : I → ℝ} (h : x ∈ layer t) {j : I} (hne : x ≠ tip j t) :
    x j < t := by
  apply lt_of_le_of_ne (coord_le h j)
  intro he
  apply hne
  apply tip_only h
  intro i hi
  have hsum : (∑ l ∈ Finset.univ.erase j, x l) + x j = t :=
    (Finset.sum_erase_add _ x (Finset.mem_univ j)).trans h.2
  have hz : ∑ l ∈ Finset.univ.erase j, x l = 0 := by linarith
  exact (Finset.sum_eq_zero_iff_of_nonneg (fun l _ => h.1 l)).mp hz i
    (Finset.mem_erase.mpr ⟨hi, Finset.mem_univ _⟩)

/-- A point strictly above every minimum and outside both candidate slices.
The two maximizing points exist by compactness, even at boundary slices. -/
theorem missing [Nontrivial I] {A B : Set (I → ℝ)} {ρ : ℝ}
    (ha : A ⊆ layer (1+ρ)) (hb : B ⊆ layer ρ)
    (trace : ∀ (i : I) (x : I → ℝ), x i = 0 → (x ∈ A ↔ x ∈ expected B))
    (j : I) (miss : tip j ρ ∉ B)
    (ma : ∃ a ∈ A, ∀ x ∈ A, x j ≤ a j) (mb : ∃ b ∈ B, ∀ x ∈ B, x j ≤ b j) :
    ∃ y : I → ℝ, (∑ i, y i) = 1+ρ ∧ (∀ i, 0 < y i) ∧ y ∉ A ∧ y ∉ expected B := by
  obtain ⟨a, aA, ha'⟩ := ma
  obtain ⟨b, bB, hb'⟩ := mb
  have ltA : a j < 1+ρ := below (ha aA) (fun e => miss ((corner hb trace j).mp (e ▸ aA)))
  have ltB : b j < ρ := below (hb bB) (fun e => miss (e ▸ bB))
  let m := max (a j) (1 + b j)
  have hm : m < 1 + ρ := max_lt ltA (by linarith)
  have ma' : a j ≤ m := le_max_left _ _
  have mb' : 1+b j ≤ m := le_max_right _ _
  have mp : 0 ≤ m := le_trans ((ha aA).1 j) ma'
  let c := (1 + ρ - m) / (Fintype.card I : ℝ)
  have hc : (0 : ℝ) < Fintype.card I := by exact_mod_cast Fintype.card_pos
  have cp : 0 < c := div_pos (sub_pos.mpr hm) hc
  let y : I → ℝ := fun i => tip j m i + c
  have hy : m < y j := by simp [y, tip, cp]
  refine ⟨y, ?_, fun i => add_pos_of_nonneg_of_pos ((tip_mem j mp).1 i) cp, ?_, ?_⟩
  · simp only [y, Finset.sum_add_distrib, (tip_mem j mp).2, Finset.sum_const,
      Finset.card_univ, nsmul_eq_mul, c, mul_div_cancel₀ _ hc.ne']
    linarith
  · intro h
    linarith only [hy, ha' y h, ma']
  · rintro ⟨u, hu, q, hq, he⟩
    rw [he, Pi.add_apply] at hy
    linarith only [hy, coord_le hu j, hb' q hq, mb']

end Corner

#print axioms minTrace
#print axioms corner
#print axioms rigid
#print axioms missing

end Exchange
