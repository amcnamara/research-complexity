import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.LinearAlgebra.Dimension.Finrank
import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.Dual.Lemmas
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Use distinct coordinate functionals on the full space, merging
duplicate restrictions before choosing any of the individual bases. -/
namespace ExcessReview
open Module Submodule Finset
open scoped Classical
variable {V : Type*} [AddCommGroup V] [Module ℝ V] [FiniteDimensional ℝ V]

/-- Extract a full set of t independent functionals, possibly trimming
a larger basis. The initial rank is measured on any one other space. -/
theorem extract (S : Finset (Dual ℝ V)) (Y : Submodule ℝ V) (t : ℕ)
    (cross : t + finrank ℝ (Y ⊓ (span ℝ (S : Set (Dual ℝ V))).dualCoannihilator :
      Submodule ℝ V) ≤ finrank ℝ Y) :
    ∃ J : Finset (Dual ℝ V), J ⊆ S ∧ J.card = t ∧ LinearIndepOn ℝ id (J : Set (Dual ℝ V)) := by
  let F := span ℝ (S : Set (Dual ℝ V))
  have room : t ≤ finrank ℝ F := by
    have a := Subspace.finrank_add_finrank_dualCoannihilator_eq F
    have b := Submodule.finrank_sup_add_finrank_inf_eq Y F.dualCoannihilator
    have c := Submodule.finrank_le (Y ⊔ F.dualCoannihilator : Submodule ℝ V)
    change t + finrank ℝ (Y ⊓ F.dualCoannihilator : Submodule ℝ V) ≤ finrank ℝ Y at cross
    omega
  obtain ⟨B,hB,eq,ind⟩ := exists_linearIndependent ℝ (S : Set (Dual ℝ V))
  have fin := S.finite_toSet.subset hB
  let T := fin.toFinset
  have ht : (T : Set (Dual ℝ V)) = B := fin.coe_toFinset
  have hT : LinearIndepOn ℝ id (T : Set (Dual ℝ V)) := by rw [ht]; exact ind
  have card : t ≤ T.card := by
    rw [← finrank_span_finset_eq_card hT,ht,eq]
    exact room
  obtain ⟨J,hj,n⟩ := exists_subset_card_eq card
  have ts : T ⊆ S := by
    intro q hq
    exact hB (ht ▸ (show q ∈ (T : Set (Dual ℝ V)) from hq))
  exact ⟨J,hj.trans ts,n,hT.mono (show (J : Set (Dual ℝ V)) ⊆ T from hj)⟩

/-- A crossed rank is a lower bound for the dimension outside the
other space. This does not require a direct sum. -/
theorem outside (X Y : Submodule ℝ V) (T : Submodule ℝ (Dual ℝ V)) (t : ℕ)
    (kill : T ≤ X.dualAnnihilator)
    (cross : t + finrank ℝ (Y ⊓ T.dualCoannihilator : Submodule ℝ V) ≤ finrank ℝ Y) :
    t + finrank ℝ (X ⊓ Y : Submodule ℝ V) ≤ finrank ℝ Y := by
  have le : X ≤ T.dualCoannihilator := by
    intro x hx
    exact (mem_dualCoannihilator x).mpr (fun f hf => (mem_dualAnnihilator f).mp (kill hf) x hx)
  exact le_trans (Nat.add_le_add_left (Submodule.finrank_mono (le_inf inf_le_right
    (inf_le_left.trans le))) t) cross

/-- Coordinate lists may be reused in multiple different supports.
Only the overlap inside one independent list is counted for each pair. -/
theorem overlap (X Y : Submodule ℝ V) (T U : Submodule ℝ (Dual ℝ V))
    (I J : Finset (Dual ℝ V)) (t : ℕ) (hi : (I : Set (Dual ℝ V)) ⊆ T)
    (hj : (J : Set (Dual ℝ V)) ⊆ U) (ind : LinearIndepOn ℝ id (I : Set (Dual ℝ V)))
    (hx : T ≤ X.dualAnnihilator) (hy : U ≤ Y.dualAnnihilator)
    (cx : t + finrank ℝ (Y ⊓ T.dualCoannihilator : Submodule ℝ V) ≤ finrank ℝ Y)
    (cy : t + finrank ℝ (X ⊓ U.dualCoannihilator : Submodule ℝ V) ≤ finrank ℝ X) :
    (I ∩ J).card + 2*t ≤ finrank ℝ V := by
  let Z : Submodule ℝ V := X ⊔ Y
  have twice : 2*t ≤ finrank ℝ Z := by
    have h := outside X Y T t hx cx
    have g := outside Y X U t hy cy
    rw [inf_comm Y X] at g
    unfold Z
    have e := Submodule.finrank_sup_add_finrank_inf_eq X Y
    omega
  have common : span ℝ (↑(I ∩ J) : Set (Dual ℝ V)) ≤ Z.dualAnnihilator := by
    apply span_le.mpr
    intro f hf
    obtain ⟨a,b⟩ := mem_inter.mp hf
    apply (mem_dualAnnihilator f).mpr
    intro z hz
    obtain ⟨x,ax,y,by',rfl⟩ := mem_sup.mp hz
    rw [map_add,(mem_dualAnnihilator _).mp (hx (hi a)) x ax,
      (mem_dualAnnihilator _).mp (hy (hj b)) y by',add_zero]
  have card := Submodule.finrank_mono common
  have ind' : LinearIndepOn ℝ id (↑(I ∩ J) : Set (Dual ℝ V)) :=
    ind.mono (fun _ h => (mem_inter.mp h).1)
  rw [finrank_span_finset_eq_card ind'] at card
  have eq := Subspace.finrank_add_finrank_dualAnnihilator_eq Z
  omega

#print axioms extract
#print axioms outside
#print axioms overlap

end ExcessReview
