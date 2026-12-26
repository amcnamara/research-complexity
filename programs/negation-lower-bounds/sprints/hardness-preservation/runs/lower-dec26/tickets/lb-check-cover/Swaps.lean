import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Max

open Finset
namespace FixedWeight

variable {I : Type} [DecidableEq I]

def wins (F : Finset (Finset I)) (X : Finset I) : Prop :=
  ∃ W ∈ F, W ⊆ X

/-- Pick a witness needing the fewest points outside P among those
reachable by adding S. Every witness reachable with only these extra
points must use all of them. -/
theorem core (F : Finset (Finset I)) (S P : Finset I) (plant : S ∈ F) :
    ∃ W ∈ F, (W \ P) ⊆ S ∧
      ∀ T ∈ F, T ⊆ P ∪ (W \ P) → (W \ P) ⊆ T := by
  let G := F.filter fun T => T \ P ⊆ S
  have ne : G.Nonempty := ⟨S, mem_filter.mpr ⟨plant, sdiff_subset⟩⟩
  obtain ⟨W, hW, small⟩ := exists_min_image G (fun T => (T \ P).card) ne
  obtain ⟨wf, ws⟩ := mem_filter.mp hW
  refine ⟨W, wf, ws, ?_⟩
  intro T tf sub
  have h : T \ P ⊆ W \ P := by
    intro i hi
    obtain ⟨it, ip⟩ := mem_sdiff.mp hi
    exact (mem_union.mp (sub it)).resolve_left ip
  have tg : T ∈ G := mem_filter.mpr ⟨tf, h.trans ws⟩
  have eq : T \ P = W \ P := eq_of_subset_of_card_le h (small T tg)
  rw [← eq]
  exact sdiff_subset

/-- B is the fixed exterior of ones, R the exchange reservoir, S the plant.
The existence of a full rectangle of equal-weight losers is simultaneous
over all witnesses, including witnesses with the same outside part. -/
theorem swaps (F : Finset (Finset I)) (B R S : Finset I) (k j : ℕ)
    (plant : S ∈ F) (width : ∀ T ∈ F, T.card ≤ k)
    (pool : ∀ T ∈ F, j < (T \ (B ∪ R)).card)
    (fresh : Disjoint B (R ∪ S)) (size : R.card = 2*k) :
    ∃ W ∈ F, ∃ X K : Finset I,
      W ⊆ X ∧ B ⊆ X ∧ X ⊆ B ∪ (R ∪ S) ∧ X.card = B.card + k ∧
      K ⊆ S ∧ K ⊆ W ∧ j < K.card ∧ k ≤ (R \ X).card ∧
      ∀ v ∈ K, ¬wins F (X.erase v) ∧
        ∀ w ∈ R \ X, (insert w (X.erase v)).card = X.card ∧
          W \ insert w (X.erase v) = {v} ∧ ¬wins F (insert w (X.erase v)) := by
  let P := B ∪ R
  obtain ⟨W, wf, ws, must⟩ := core F S P plant
  let K := W \ P
  have hk : K ⊆ W := sdiff_subset
  have room : W \ B ⊆ R ∪ K := by
    intro i hi
    obtain ⟨iw, ib⟩ := mem_sdiff.mp hi
    by_cases ir : i ∈ R
    · exact mem_union_left _ ir
    · exact mem_union_right _ (mem_sdiff.mpr
        ⟨iw, fun ip => ir ((mem_union.mp ip).resolve_left ib)⟩)
  have big : k ≤ (R ∪ K).card :=
    (show k ≤ R.card by omega).trans (card_le_card subset_union_left)
  obtain ⟨U, wu, ur, count⟩ := exists_subsuperset_card_eq room
    ((card_le_card sdiff_subset).trans (width W wf)) big
  let X := B ∪ U
  have live : U ⊆ R ∪ S := ur.trans (union_subset_union (Subset.rfl) ws)
  have wx : W ⊆ X := by
    intro i iw
    by_cases ib : i ∈ B
    · exact mem_union_left _ ib
    · exact mem_union_right _ (wu (mem_sdiff.mpr ⟨iw, ib⟩))
  have fixed : X.card = B.card + k := by
    have disj : Disjoint B U := Disjoint.mono_right live fresh
    exact (card_union_of_disjoint disj).trans (by rw [count])
  have reserve : k ≤ (R \ X).card := by
    have h : R \ U ⊆ R \ X := by
      intro i hi
      obtain ⟨ir, iu⟩ := mem_sdiff.mp hi
      apply mem_sdiff.mpr
      exact ⟨ir, fun ix => iu ((mem_union.mp ix).resolve_left
        (fun ib => disjoint_left.mp fresh ib (mem_union_left _ ir)))⟩
    have n := card_le_card_sdiff_add_card (s := R) (t := U)
    exact (show k ≤ (R \ U).card by omega).trans (card_le_card h)
  refine ⟨W, wf, X, K, wx, subset_union_left, union_subset_union Subset.rfl live,
    fixed, ws, hk, pool W wf, reserve, ?_⟩
  intro v vk
  have vw := hk vk
  have vx := wx vw
  have exc : X.erase v ⊆ P ∪ K := by
    intro i hi
    rcases mem_union.mp (mem_of_mem_erase hi) with ib | iu
    · exact mem_union_left _ (mem_union_left _ ib)
    · rcases mem_union.mp (ur iu) with ir | ik
      · exact mem_union_left _ (mem_union_right _ ir)
      · exact mem_union_right _ ik
  have avoid (A : Finset I) (ha : A ⊆ P ∪ K) (hv : v ∉ A) : ¬wins F A := by
    rintro ⟨T, tf, ta⟩
    exact hv (ta (must T tf (ta.trans ha) vk))
  refine ⟨avoid _ exc (show v ∉ X.erase v by simp), ?_⟩
  intro w hw
  obtain ⟨wr, nx⟩ := mem_sdiff.mp hw
  have nv : v ∉ insert w (X.erase v) := by
    intro h
    exact nx (((mem_insert.mp h).resolve_right (show v ∉ X.erase v by simp)) ▸ vx)
  have no := avoid _ (insert_subset (mem_union_left K (mem_union_right B wr)) exc) nv
  refine ⟨?_, ?_, no⟩
  · rw [card_insert_of_not_mem (fun h => nx (mem_of_mem_erase h)), card_erase_of_mem vx]
    have pos := card_pos.mpr (show X.Nonempty from ⟨v, vx⟩)
    omega
  · ext i
    rw [mem_singleton, mem_sdiff]
    constructor
    · rintro ⟨iw, miss⟩
      apply Classical.byContradiction
      intro ne
      exact miss (mem_insert_of_mem (mem_erase.mpr ⟨ne, wx iw⟩))
    · rintro rfl
      exact ⟨vw, nv⟩

#print axioms core
#print axioms swaps
end FixedWeight
