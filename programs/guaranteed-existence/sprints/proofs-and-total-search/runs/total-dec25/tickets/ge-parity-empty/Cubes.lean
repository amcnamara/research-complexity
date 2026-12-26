import Local
import Mathlib.Tactic.Ring

open Finset
open scoped Classical
noncomputable section
namespace EmptySupport
variable {F E R : Type*} [Field F] [DecidableEq E] [DecidableEq R]

/- The alternating sum and coefficient extraction adapt the earlier
   ge-parity-board/Exact.lean to an arbitrary field. -/
theorem alternating (F : Type*) [Field F] (Z A : Finset E) :
    (∑ T ∈ Z.powerset, (-1 : F)^T.card * mark F T A) =
      if Disjoint Z A then 1 else 0 := by
  let g := fun x => if x ∈ A then (-1 : F) else 0
  calc
    _ = ∏ x ∈ Z, (1 + g x) := by
      rw [prod_one_add]
      refine sum_congr rfl fun T _ => ?_
      by_cases h : T ⊆ A
      · have hh : (∏ x ∈ T, g x) = ∏ _x ∈ T, (-1 : F) :=
          prod_congr rfl fun x hx => if_pos (h hx)
        simp [mark, h, hh]
      · obtain ⟨x, hx, hn⟩ := not_subset.mp h
        have hz : g x = 0 := if_neg hn
        rw [prod_eq_zero hx hz]
        simp [mark, h]
    _ = _ := by
      split
      · rename_i h
        exact prod_eq_one fun x hx => by simp [g, disjoint_left.mp h hx]
      · rename_i h
        obtain ⟨x,hx,ha⟩ := not_disjoint_iff.mp h
        exact prod_eq_zero hx (by simp [g, ha])

def diff (S : Finset E) (f : Finset E → F) : F :=
  ∑ T ∈ S.powerset, (-1 : F)^T.card * f (S \ T)

theorem coefficient (F : Type*) [Field F] (P S : Finset E) :
    diff S (mark F P) = if S = P then 1 else 0 := by
  by_cases hp : P ⊆ S
  · have eq : diff S (mark F P) = if Disjoint S (S \ P) then 1 else 0 := by
      rw [← alternating F]
      refine sum_congr rfl fun T ht => ?_
      have hts := mem_powerset.mp ht
      have h : P ⊆ S \ T ↔ T ⊆ S \ P := by
        constructor
        · intro h x hx
          exact mem_sdiff.mpr ⟨hts hx, fun hx' => (mem_sdiff.mp (h hx')).2 hx⟩
        · intro h x hx
          exact mem_sdiff.mpr ⟨hp hx, fun hx' => (mem_sdiff.mp (h hx')).2 hx⟩
      simp only [mark, h]
    rw [eq]
    by_cases e : S = P
    · simp [e]
    · have hn : ¬Disjoint S (S \ P) := by
        intro hd
        apply e
        exact Subset.antisymm (fun _ hx => by
          by_contra h
          exact disjoint_left.mp hd hx (mem_sdiff.mpr ⟨hx,h⟩)) hp
      simp [e, hn]
  · have e : S ≠ P := fun h => hp (by rw [h])
    rw [if_neg e]
    refine sum_eq_zero fun T _ => ?_
    have h : ¬P ⊆ S \ T := fun ht => hp (ht.trans sdiff_subset)
    simp [mark, h]


def cube (F : Type*) [Field F] (P Z M : Finset E) :=
  mark F P M * if Disjoint Z M then 1 else 0

theorem expand (F : Type*) [Field F] (P Z M : Finset E) :
    cube F P Z M = ∑ T ∈ Z.powerset, (-1 : F)^T.card * mark F (P ∪ T) M := by
  rw [cube, ← alternating F, mul_sum]
  refine sum_congr rfl fun T _ => ?_
  by_cases hp : P ⊆ M <;> by_cases ht : T ⊆ M <;>
    simp [mark, union_subset_iff, hp, ht]

variable [Fintype E]

def test (w : Finset E → F) (f : Finset E → F) : F :=
  ∑ S, w S * diff S f

theorem on_mark (w : Finset E → F) (P : Finset E) : test w (mark F P) = w P := by
  simp only [test, coefficient, mul_ite, mul_one, mul_zero, sum_ite_eq', mem_univ, if_true]

theorem test_sum {I : Type*} (w : Finset E → F)
    (s : Finset I) (c : I → F) (f : I → Finset E → F) :
    test w (fun X => ∑ i ∈ s, c i * f i X) = ∑ i ∈ s, c i * test w (f i) := by
  unfold test diff
  simp only [mul_sum]
  rw [sum_comm (s := s)]
  refine sum_congr rfl fun S _ => ?_
  rw [sum_comm (s := s)]
  refine sum_congr rfl fun T _ => sum_congr rfl fun i _ => ?_
  ring

namespace Family
variable (D : Family E) (row : E → R)

/-- Charge one row for each row touched. The chosen source is included even
    when the underlying row is isolated. -/
def touches (row : E → R) (i : R) (P Z : Finset E) := insert i ((P ∪ Z).image row)

lemma kill {t : ℕ} {w : Finset E → F} (hw : D.Consistent row w t)
    (P Z : Finset E) (i : R) (empty : ∀ e, row e = i → e ∈ Z)
    (small : (touches row i P Z).card ≤ t) : test w (cube F P Z) = 0 := by
  obtain ⟨V,hV,L,hl⟩ := hw.2.2 _ small
  have hi : i ∈ V := hV (mem_insert_self _ _)
  have vanish : (∑ T ∈ Z.powerset, ((-1 : F)^T.card) • D.col row F V (P ∪ T)) = 0 := by
    funext M
    have hr : i ∈ M.val.image row := by rw [M.property.2]; exact hi
    obtain ⟨e,he,heq⟩ := mem_image.mp hr
    have hd : ¬Disjoint Z M.val := not_disjoint_iff.mpr ⟨e, empty e heq, he⟩
    simp only [sum_apply, Pi.smul_apply, smul_eq_mul, col, ← expand, Pi.zero_apply]
    simp [cube,hd]
  have eh : cube F P Z = (fun X =>
      ∑ T ∈ Z.powerset, (-1 : F)^T.card * mark F (P ∪ T) X) := funext (expand F P Z)
  rw [eh,test_sum w Z.powerset (fun T => (-1:F)^T.card) (fun T => mark F (P ∪ T))]
  have zero := congrArg L vanish
  rw [map_sum,map_zero] at zero
  refine Eq.trans (sum_congr rfl fun T ht => ?_) zero
  rw [map_smul, smul_eq_mul, on_mark, hl]
  exact (image_mono row (union_subset_union (Subset.refl P) (mem_powerset.mp ht))).trans
    (subset_insert _ _)

theorem obstruction {I : Type*} {t r : ℕ} (C : D.Cover row t r)
    (s : Finset I) (P Z : I → Finset E) (i : I → R) (c : I → F)
    (legal : ∀ j ∈ s, ∀ e, row e = i j → e ∈ Z j)
    (identity : ∀ M, D.ok M → ∑ j ∈ s, c j * cube F (P j) (Z j) M = 1) :
    ∃ j ∈ s, c j ≠ 0 ∧ t < (touches row (i j) (P j) (Z j)).card := by
  obtain ⟨w,hw⟩ := D.weights row F C
  have eq : test w (fun M => ∑ j ∈ s, c j * cube F (P j) (Z j) M) =
      test w (mark F ∅) := by
    refine sum_congr rfl fun M _ => ?_
    by_cases h : D.ok M
    · congr 1
      refine sum_congr rfl fun T _ => ?_
      dsimp only
      rw [identity (M \ T) (D.down sdiff_subset h)]
      simp [mark]
    · rw [hw.2.1 M h, zero_mul, zero_mul]
  rw [test_sum w s c (fun j => cube F (P j) (Z j)), on_mark, hw.1] at eq
  refine Classical.byContradiction fun bad => ?_
  have hzero (j : I) (hj : j ∈ s) : c j * test w (cube F (P j) (Z j)) = 0 := by
    by_cases hc : c j = 0
    · rw [hc, zero_mul]
    have small : (touches row (i j) (P j) (Z j)).card ≤ t :=
      le_of_not_gt fun hh => bad ⟨j,hj,hc,hh⟩
    rw [D.kill row hw _ _ _ (legal j hj) small, mul_zero]
  exact zero_ne_one ((sum_eq_zero hzero).symm.trans eq)

#print axioms kill
#print axioms obstruction

end Family
end EmptySupport
