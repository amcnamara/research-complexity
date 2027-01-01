import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.LinearAlgebra.Dimension.Finrank
import Mathlib.LinearAlgebra.Dual.Lemmas
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- The cut charge after clipping a supported covector, including any
   noninjective linear map subsequently applied to those covectors. -/
namespace ConnectReview
open Module Submodule LinearMap
variable {V W : Type*} [AddCommGroup V] [Module ℝ V] [FiniteDimensional ℝ V]
  [AddCommGroup W] [Module ℝ W]

private theorem onSubspace (t : V →ₗ[ℝ] W) (A : Submodule ℝ V) :
    finrank ℝ (A.map t) + finrank ℝ (A ⊓ ker t : Submodule ℝ V) = finrank ℝ A := by
  have h := (t ∘ₗ A.subtype).finrank_range_add_finrank_ker
  rw [range_comp, range_subtype, ← finrank_map_subtype_eq A (ker (t ∘ₗ A.subtype)),
    ker_comp, map_comap_eq, range_subtype] at h
  exact h

/-- Restricting a vector in M modulo M detects just the two-sided cut.
    The projection e is coordinate clipping, with idempotence as hypothesis. -/
theorem fullCharge (e : V →ₗ[ℝ] V) (M : Submodule ℝ V)
    (he : ∀ x, e (e x) = e x) :
    finrank ℝ (M.map (M.mkQ ∘ₗ e)) + finrank ℝ (M ⊓ ker e : Submodule ℝ V) +
      finrank ℝ (M ⊓ ker (e - LinearMap.id) : Submodule ℝ V) = finrank ℝ M := by
  let L := M ⊓ ker e
  let R := M ⊓ ker (e - LinearMap.id)
  have heq : (M ⊓ ker (M.mkQ ∘ₗ e) : Submodule ℝ V) = L ⊔ R := by
    rw [ker_comp, ker_mkQ]
    refine le_antisymm (fun x hx => ?_) (sup_le (fun x hx => ?_) (fun x hx => ?_))
    · have h : e x ∈ M := hx.2
      refine mem_sup.mpr ⟨x - e x, ⟨M.sub_mem hx.1 h, ?_⟩, e x, ⟨h, ?_⟩,
        sub_add_cancel x _⟩
      · change e (x - e x) = 0
        rw [map_sub, he, sub_self]
      · exact sub_eq_zero.mpr (he x)
    · exact ⟨hx.1, show e x ∈ M by rw [show e x = 0 from hx.2]; exact M.zero_mem⟩
    · have h : e x = x := sub_eq_zero.mp (show e x - x = 0 from hx.2)
      exact ⟨hx.1, show e x ∈ M by rw [h]; exact hx.1⟩
  have hd : Disjoint L R := by
    apply disjoint_def.mpr
    intro x h k
    exact (sub_eq_zero.mp (show e x - x = 0 from k.2)).symm.trans h.2
  have hj := finrank_sup_add_finrank_inf_eq L R
  rw [hd.eq_bot, finrank_bot, add_zero] at hj
  have h := onSubspace (M.mkQ ∘ₗ e) M
  rw [heq, hj, ← add_assoc] at h
  exact h

/-- H imposes the forbidden-coordinate support and is stable under clipping.
    The rank of any further image of the clipped tests is bounded by its
    rank on the original tests plus the kernel cut. -/
theorem hiddenCharge (e : V →ₗ[ℝ] V) (K : Submodule ℝ V)
    (H : Submodule ℝ (Dual ℝ V)) (stable : H.map e.dualMap ≤ H)
    (t : Dual ℝ V →ₗ[ℝ] W) :
    let A := H ⊓ K.dualAnnihilator
    finrank ℝ ((A.map e.dualMap).map t) ≤
      finrank ℝ (A.map t) + finrank ℝ (K.map (K.mkQ ∘ₗ e)) := by
  intro A
  let R := A.map e.dualMap
  let J := K ⊓ ker (K.mkQ ∘ₗ e)
  have hR : R ≤ J.dualAnnihilator := by
    intro φ hφ
    obtain ⟨ψ, hψ, rfl⟩ := mem_map.mp hφ
    apply (mem_dualAnnihilator _).mpr
    intro v hv
    have hev : e v ∈ ker K.mkQ := hv.2
    rw [ker_mkQ] at hev
    exact (mem_dualAnnihilator _).mp hψ.2 _ hev
  have hK : K.dualAnnihilator ≤ J.dualAnnihilator :=
    Subspace.dualAnnihilator_le_dualAnnihilator_iff.mpr inf_le_left
  have hA : R ⊓ K.dualAnnihilator ≤ A :=
    inf_le_inf ((map_mono (show A ≤ H from inf_le_left)).trans stable) le_rfl
  let B := R ⊓ K.dualAnnihilator
  have cost : finrank ℝ R ≤ finrank ℝ B + finrank ℝ (K.map (K.mkQ ∘ₗ e)) := by
    have hsup := finrank_mono (sup_le hR hK)
    have hj : finrank ℝ (K.map (K.mkQ ∘ₗ e)) + finrank ℝ J = finrank ℝ K :=
      onSubspace _ K
    dsimp only [B]
    linarith only [hsup, hj, finrank_sup_add_finrank_inf_eq R K.dualAnnihilator,
      Subspace.finrank_add_finrank_dualAnnihilator_eq K,
      Subspace.finrank_add_finrank_dualAnnihilator_eq J]
  have hB : B ≤ R := inf_le_left
  have hkle := finrank_mono (inf_le_inf_right (ker t) hB)
  have hmap : finrank ℝ (B.map t) ≤ finrank ℝ (A.map t) :=
    finrank_mono (map_mono hA)
  change finrank ℝ (R.map t) ≤ _
  linarith only [cost, hkle, hmap, onSubspace t R, onSubspace t B]

/-- One paid group after applying the fixed section transpose and the
    common transformation t. S is the transformed signed graph and U is
    the span available on this group. No direct sum of group images is used. -/
theorem paidGroup [FiniteDimensional ℝ W] (e : V →ₗ[ℝ] V) (K : Submodule ℝ V)
    (H : Submodule ℝ (Dual ℝ V)) (stable : H.map e.dualMap ≤ H)
    (t : Dual ℝ V →ₗ[ℝ] W) (S U : Submodule ℝ W) (δ : ℕ)
    (hexcess : finrank ℝ ((H ⊓ K.dualAnnihilator).map (S.mkQ ∘ₗ t)) ≤ δ)
    (hlocal : ((H ⊓ K.dualAnnihilator).map e.dualMap).map t ≤ U) :
    finrank ℝ (((H ⊓ K.dualAnnihilator).map e.dualMap).map t) ≤
      finrank ℝ (U ⊓ S : Submodule ℝ W) + δ + finrank ℝ (K.map (K.mkQ ∘ₗ e)) := by
  let B := (H ⊓ K.dualAnnihilator).map e.dualMap
  have h := hiddenCharge e K H stable (S.mkQ ∘ₗ t)
  change finrank ℝ (B.map (S.mkQ ∘ₗ t)) ≤ _ at h
  have hdim := onSubspace S.mkQ (B.map t)
  rw [ker_mkQ, ← Submodule.map_comp] at hdim
  have hi : finrank ℝ (B.map t ⊓ S : Submodule ℝ W) ≤ finrank ℝ (U ⊓ S : Submodule ℝ W) :=
    finrank_mono (inf_le_inf_right _ hlocal)
  change finrank ℝ (B.map t) ≤ _
  linarith only [hdim, h, hexcess, hi]

#print axioms fullCharge
#print axioms hiddenCharge
#print axioms paidGroup

end ConnectReview
