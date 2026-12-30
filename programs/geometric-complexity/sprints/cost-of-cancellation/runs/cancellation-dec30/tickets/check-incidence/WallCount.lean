import Mathlib.LinearAlgebra.Dual.Lemmas
import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Max
import Mathlib.Data.Finset.Powerset
import Mathlib.Tactic.Choose
import Mathlib.Tactic.Linarith

/- A finite cover of one price cone by cones with b rows each.
   Bound the number of distinct rank-r active spans of the original cone.
   No fan structure, simplicity or full dimensionality of the pieces is assumed. -/
namespace Incidence

open Module

variable {V I L : Type} [AddCommGroup V] [Module ℝ V]

def Fits (a : I → Dual ℝ V) (w : V) := ∀ i, 0 ≤ a i w

noncomputable def tight (a : I → Dual ℝ V) (w : V) : Submodule ℝ (Dual ℝ V) :=
  Submodule.span ℝ (a '' {i | a i w = 0})

lemma active {a : I → Dual ℝ V} {w : V} {i : I} (h : a i w = 0) :
    a i ∈ tight a w :=
  Submodule.subset_span ⟨i, h, rfl⟩

/-- A positive step along h keeps all initially positive rows positive. -/
lemma step [Fintype I] (a : I → Dual ℝ V) (w h : V) :
    ∃ t : ℝ, 0 < t ∧ ∀ i, 0 < a i w → 0 < a i (w + t • h) := by
  classical
  let s := Finset.univ.filter fun i => 0 < a i w ∧ a i h < 0
  by_cases hs : s.Nonempty
  · obtain ⟨i, hi, hmin⟩ := s.exists_min_image (fun j => a j w / -a j h) hs
    have hp : 0 < a i w ∧ a i h < 0 := (Finset.mem_filter.mp hi).2
    obtain ⟨t, ht, hu⟩ := exists_between (div_pos hp.1 (neg_pos.mpr hp.2))
    refine ⟨t, ht, ?_⟩
    intro j hj
    rw [map_add, map_smul, smul_eq_mul]
    rcases lt_or_ge (a j h) 0 with hn | hn
    · have hlt := lt_of_lt_of_le hu (hmin j
        (Finset.mem_filter.mpr ⟨Finset.mem_univ _, hj, hn⟩))
      have hm := (lt_div_iff₀ (neg_pos.mpr hn)).mp hlt
      rw [mul_neg] at hm
      linarith
    · exact add_pos_of_pos_of_nonneg hj (mul_nonneg ht.le hn)
  · refine ⟨1, one_pos, ?_⟩
    intro j hj
    have hn : 0 ≤ a j h := le_of_not_gt fun e =>
      hs ⟨j, Finset.mem_filter.mpr ⟨Finset.mem_univ _, hj, e⟩⟩
    rw [one_smul, map_add]
    exact add_pos_of_pos_of_nonneg hj hn

variable [FiniteDimensional ℝ V]

/-- A smaller cone passing through w forces all the original active rows
    to lie in its own active span. -/
theorem contained [Fintype L] (a : I → Dual ℝ V) (d : L → Dual ℝ V)
    (sub : ∀ x, Fits d x → Fits a x) {w : V} (hw : Fits d w) :
    tight a w ≤ tight d w := by
  have allow (h : V) (hh : h ∈ (tight d w).dualCoannihilator) :
      ∃ t : ℝ, 0 < t ∧ Fits d (w + t • h) := by
    obtain ⟨t, ht, hs⟩ := step d w h
    refine ⟨t, ht, ?_⟩
    intro j
    rcases (hw j).eq_or_lt with he | hp
    · have hhj := (Submodule.mem_dualCoannihilator _).mp hh _ (active he.symm)
      rw [map_add, map_smul, smul_eq_mul, hhj, mul_zero, add_zero]
      exact hw j
    · exact (hs j hp).le
  apply Submodule.span_le.mpr
  rintro _ ⟨i, hi, rfl⟩
  change a i w = 0 at hi
  have nonneg (h : V) (hh : h ∈ (tight d w).dualCoannihilator) : 0 ≤ a i h := by
    obtain ⟨t, ht, hf⟩ := allow h hh
    have he := sub _ hf i
    rw [map_add, hi, zero_add, map_smul, smul_eq_mul] at he
    exact nonneg_of_mul_nonneg_right he ht
  rw [← Subspace.dualCoannihilator_dualAnnihilator_eq (W := tight d w)]
  apply (Submodule.mem_dualAnnihilator _).mpr
  intro h hh
  have hn := nonneg (-h) (Submodule.neg_mem _ hh)
  rw [map_neg, neg_nonneg] at hn
  exact le_antisymm hn (nonneg h hh)

/-- Perturb within the same original face so no spurious row vanishes,
    simultaneously for the full list of candidate cover rows. -/
theorem avoid [Fintype I] [Fintype L] (a : I → Dual ℝ V) (d : L → Dual ℝ V)
    {w : V} (hw : Fits a w) :
    ∃ y, Fits a y ∧ tight a y = tight a w ∧ ∀ i, d i y = 0 → d i ∈ tight a w := by
  classical
  have build (s : Finset L) :
      ∃ x, Fits a x ∧ tight a x = tight a w ∧ ∀ i ∈ s, d i x = 0 → d i ∈ tight a w := by
    induction s using Finset.induction_on with
    | empty => exact ⟨w, hw, rfl, by simp⟩
    | @insert j s _ ih =>
      obtain ⟨x, hx, he, hg⟩ := ih
      by_cases ok : d j x = 0 → d j ∈ tight a w
      · exact ⟨x, hx, he, fun i hi => by
          rcases Finset.mem_insert.mp hi with rfl | h
          · exact ok
          · exact hg i h⟩
      push_neg at ok
      have hn : d j ∉ (tight a w).dualCoannihilator.dualAnnihilator := by
        rw [Subspace.dualCoannihilator_dualAnnihilator_eq]
        exact ok.2
      rw [Submodule.mem_dualAnnihilator] at hn
      push_neg at hn
      obtain ⟨h, hh, hj⟩ := hn
      let allRows : I ⊕ (L ⊕ L) → Dual ℝ V :=
        Sum.elim a (Sum.elim d (fun i => -d i))
      obtain ⟨t, ht, hp⟩ := step allRows x h
      let y := x + t • h
      have ha (i : I) : a i x = 0 → a i y = 0 := by
        intro hi
        have hm : a i ∈ tight a w := he ▸ active hi
        have h0 := (Submodule.mem_dualCoannihilator _).mp hh _ hm
        simp only [y, map_add, map_smul, hi, h0, smul_zero, add_zero]
      have hb (i : I) : 0 < a i x → 0 < a i y := hp (Sum.inl i)
      have hf : Fits a y := by
        intro i
        rcases (hx i).eq_or_lt with h0 | hpos
        · exact (ha i h0.symm).ge
        · exact (hb i hpos).le
      have hy : tight a y = tight a w := by
        have hs : {i | a i y = 0} = {i | a i x = 0} := by
          ext i
          exact ⟨fun h0 => le_antisymm (le_of_not_gt fun hpos =>
            (hb i hpos).ne' h0) (hx i), ha i⟩
        unfold tight at he ⊢
        rwa [hs]
      refine ⟨y, hf, hy, ?_⟩
      intro i hi hi0
      rcases Finset.mem_insert.mp hi with rfl | his
      · simp only [y, map_add, map_smul, smul_eq_mul, ok.1, zero_add] at hi0
        exact (mul_ne_zero ht.ne' hj hi0).elim
      · apply hg i his
        rcases lt_trichotomy (d i x) 0 with hneg | hz | hpos
        · have hprev : 0 < (-d i) x := neg_pos.mpr hneg
          have hnew : 0 < (-d i) y := hp (Sum.inr (Sum.inr i)) hprev
          simp [hi0] at hnew
        · exact hz
        · have hnew : 0 < d i y := hp (Sum.inr (Sum.inl i)) hpos
          exact (hnew.ne' hi0).elim
  obtain ⟨y, hy, he, hg⟩ := build Finset.univ
  exact ⟨y, hy, he, fun i => hg i (Finset.mem_univ i)⟩

variable {b r : ℕ} {P J : Type} [Fintype P] [Fintype J]

omit [FiniteDimensional ℝ V] in
/-- Exactly r indices suffice to recover an active span of rank r. -/
theorem selectRows (d : Fin b → Dual ℝ V) (w : V)
    (hr : finrank ℝ (tight d w) = r) :
    ∃ s : Finset (Fin b), s.card = r ∧
      Submodule.span ℝ (d '' (s : Set (Fin b))) = tight d w := by
  classical
  let v : {i // d i w = 0} → Dual ℝ V := fun i => d i.val
  have hset : Set.range v = d '' {i | d i w = 0} := by
    ext l
    constructor
    · rintro ⟨i, rfl⟩
      exact ⟨i.val, i.property, rfl⟩
    · rintro ⟨i, hi, rfl⟩
      exact ⟨⟨i, hi⟩, rfl⟩
  obtain ⟨κ, a, ha, he, hlin⟩ := exists_linearIndependent' ℝ v
  letI := Fintype.ofInjective a ha
  let f : κ → Fin b := fun k => (a k).val
  have hf : Function.Injective f := Subtype.val_injective.comp ha
  have hspan : Submodule.span ℝ (Set.range (v ∘ a)) = tight d w := by
    rw [he, hset]
    rfl
  refine ⟨Finset.univ.image f, ?_, ?_⟩
  · rw [Finset.card_image_of_injective _ hf, Finset.card_univ,
        ← finrank_span_eq_card hlin, hspan, hr]
  · have eq : d '' (↑(Finset.univ.image f) : Set (Fin b)) = Set.range (v ∘ a) := by
      ext l
      constructor
      · rintro ⟨i, hi, rfl⟩
        obtain ⟨j, _, rfl⟩ := Finset.mem_image.mp hi
        exact ⟨j, rfl⟩
      · rintro ⟨j, rfl⟩
        exact ⟨f j, Finset.mem_image.mpr ⟨j, Finset.mem_univ _, rfl⟩, rfl⟩
    rw [eq, hspan]

/-- Finite cover bound on the number of distinct rank-r active spans.
    In the application V is the edge hyperplane, and P indexes all
    independent bases of all active lift rows over the witnessing edges. -/
theorem coverCount [Fintype I] (a : I → Dual ℝ V) (d : P → Fin b → Dual ℝ V)
    (cover : ∀ x, Fits a x ↔ ∃ p, Fits (d p) x)
    (w : J → V) (hw : ∀ j, Fits a (w j))
    (hr : ∀ j, finrank ℝ (tight a (w j)) = r)
    (distinct : Function.Injective (fun j => tight a (w j))) :
    Fintype.card J ≤ Fintype.card P * b.choose r := by
  classical
  let S := Finset.powersetCard r (Finset.univ : Finset (Fin b))
  have witness (j) : ∃ p : P, ∃ s : ↥S,
      Submodule.span ℝ (d p '' (s.val : Set (Fin b))) = tight a (w j) := by
    obtain ⟨x, hx, he, hgeneric⟩ :=
      avoid a (fun i : P × Fin b => d i.1 i.2) (hw j)
    obtain ⟨p, hp⟩ := (cover x).mp hx
    have hsub : ∀ y, Fits (d p) y → Fits a y :=
      fun y h => (cover y).mpr ⟨p, h⟩
    have heq : tight (d p) x = tight a (w j) := by
      apply le_antisymm
      · apply Submodule.span_le.mpr
        rintro _ ⟨i, hi, rfl⟩
        exact hgeneric (p, i) hi
      · rw [← he]
        exact contained a (d p) hsub hp
    have dim : finrank ℝ (tight (d p) x) = r := by rw [heq, hr]
    obtain ⟨s, hs, hspan⟩ := selectRows (d p) x dim
    exact ⟨p, ⟨s, Finset.mem_powersetCard.mpr ⟨Finset.subset_univ _, hs⟩⟩,
      hspan.trans heq⟩
  choose p s decode using witness
  let code : J → P × ↥S := fun j => (p j, s j)
  have inj : Function.Injective code := by
    intro j k h
    obtain ⟨hp, hs⟩ : p j = p k ∧ s j = s k := Prod.mk.inj h
    apply distinct
    change tight a (w j) = tight a (w k)
    rw [← decode j, ← decode k, hp, hs]
  have bound := Fintype.card_le_of_injective code inj
  rw [Fintype.card_prod, Fintype.card_coe, Finset.card_powersetCard,
    Finset.card_univ, Fintype.card_fin] at bound
  exact bound

#print axioms contained
#print axioms avoid
#print axioms selectRows
#print axioms coverCount

end Incidence
