import Greedy
import Mathlib.Data.Fintype.Powerset
import Mathlib.Data.Fintype.EquivFin
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

open Finset Submodule
open scoped Classical
noncomputable section
namespace EmptySupport
variable {F E R : Type*} [Field F] [DecidableEq E] [DecidableEq R]

/-- Global order, strictly increasing under proper inclusion. -/
theorem ordering (E : Type*) [Fintype E] :
    ∃ rank : Finset E → ℕ, Function.Injective rank ∧ rank ∅ = 0 ∧
      ∀ {P Q}, P ⊂ Q → rank P < rank Q := by
  let c := Fintype.card (Finset E)
  let code := Fintype.equivFin (Finset E)
  let raw (P : Finset E) := P.card * c + (code P).val
  have lt {P Q : Finset E} (h : P.card < Q.card) : raw P < raw Q := by
    have hc : (code P).val < c := (code P).isLt
    have he := Nat.mul_le_mul_right c (show P.card+1 ≤ Q.card from h)
    rw [Nat.add_mul, one_mul] at he
    dsimp [raw]
    omega
  have small (P : Finset E) : raw ∅ ≤ raw P := by
    rcases P.eq_empty_or_nonempty with rfl | hp
    · exact le_rfl
    exact (lt (by simpa using card_pos.mpr hp)).le
  refine ⟨fun P => raw P - raw ∅, ?_, Nat.sub_self _, ?_⟩
  · intro P Q h
    change raw P - raw ∅ = raw Q - raw ∅ at h
    have he : raw P = raw Q := by
      have := small P
      have := small Q
      omega
    have hc : P.card = Q.card := by
      rcases lt_trichotomy P.card Q.card with h | h | h
      · exact (lt h).ne he |>.elim
      · exact h
      · exact (lt h).ne he.symm |>.elim
    unfold raw at he
    rw [hc] at he
    exact code.injective (Fin.ext (Nat.add_left_cancel he))
  · intro P Q h
    change raw P - raw ∅ < raw Q - raw ∅
    have := small P
    have := lt (card_lt_card h)
    omega

def mark (F : Type*) [Field F] (P M : Finset E) : F := if P ⊆ M then 1 else 0

/-- A downward closed family. In the application these are the partial matchings. -/
structure Family (E : Type*) where
  ok : Finset E → Prop
  down : ∀ {A B}, A ⊆ B → ok B → ok A

namespace Family
variable (D : Family E) (row : E → R)

def Full (T : Finset R) := {M : Finset E // D.ok M ∧ M.image row = T}

def col (F : Type*) [Field F] (T : Finset R) (P : Finset E) (M : D.Full row T) : F :=
  mark F P M.val

def restrictRows (T : Finset R) (M : Finset E) := M.filter (fun e => row e ∈ T)

def forget {T U : Finset R} (le : T ⊆ U) (M : D.Full row U) : D.Full row T :=
  ⟨restrictRows row T M.val,D.down (filter_subset _ _) M.property.1, by
    ext i
    constructor
    · intro hi
      obtain ⟨e,h,he⟩ := mem_image.mp hi
      exact he ▸ (mem_filter.mp h).2
    · intro hi
      have hm : i ∈ M.val.image row := M.property.2.symm ▸ le hi
      obtain ⟨e,he,rfl⟩ := mem_image.mp hm
      exact mem_image.mpr ⟨e,mem_filter.mpr ⟨he,hi⟩,rfl⟩⟩

structure Fixed (T U : Finset R) where
  sub : T ⊆ U
  extra : Finset E
  fresh : ∀ e ∈ extra, row e ∉ T
  extend : ∀ M : D.Full row T, D.ok (M.val ∪ extra) ∧ (M.val ∪ extra).image row = U

def add {T U : Finset R} (f : D.Fixed row T U) (M : D.Full row T) : D.Full row U :=
  ⟨M.val ∪ f.extra, f.extend M⟩

def pre {A B : Type*} (p : A → B) : (B → F) →ₗ[F] (A → F) where
  toFun := fun v a => v (p a)
  map_add' := fun _ _ => rfl
  map_smul' := fun _ _ => rfl

omit [DecidableEq E] in
lemma inside {T : Finset R} (M : D.Full row T) {P : Finset E}
    (h : P ⊆ M.val) : P.image row ⊆ T := by
  exact (image_mono (f := row) h).trans (subset_of_eq M.property.2)

lemma restrict_col {T U : Finset R} (le : T ⊆ U) {P : Finset E}
    (hp : P.image row ⊆ T) :
    pre (D.forget row le) (D.col row F T P) = D.col row F U P := by
  funext M
  have iff : P ⊆ (D.forget row le M).val ↔ P ⊆ M.val := by
    constructor
    · exact fun h => h.trans (filter_subset _ _)
    · exact fun h e he => mem_filter.mpr ⟨h he,hp (mem_image_of_mem _ he)⟩
  change mark F P (D.forget row le M).val = mark F P M.val
  simp only [mark, iff]

lemma specialize_col {T U : Finset R} (f : D.Fixed row T U) (P : Finset E) :
    pre (D.add row f) (D.col row F U P) = D.col row F T (P \ f.extra) := by
  funext M
  have iff : P ⊆ M.val ∪ f.extra ↔ P \ f.extra ⊆ M.val := by
    constructor
    · exact fun h e he => (mem_union.mp (h (mem_sdiff.mp he).1)).resolve_right (mem_sdiff.mp he).2
    · intro h e he
      by_cases hh : e ∈ f.extra
      · exact mem_union_right _ hh
      exact mem_union_left _ (h (mem_sdiff.mpr ⟨he,hh⟩))
  change mark F P (M.val ∪ f.extra) = mark F (P \ f.extra) M.val
  simp only [mark, iff]

theorem coherence {T U : Finset R} (f : D.Fixed row T U)
    (rank : Finset E → ℕ) (hr : Function.Injective rank) (h0 : rank ∅ = 0)
    (inc : ∀ {P Q}, P ⊂ Q → rank P < rank Q)
    (A : (D.Full row T → F) →ₗ[F] F) (B : (D.Full row U → F) →ₗ[F] F)
    (ha : Greedy rank (D.col row F T) ∅ A) (hb : Greedy rank (D.col row F U) ∅ B)
    {P : Finset E} (hp : P.image row ⊆ T) :
    A (D.col row F T P) = B (D.col row F U P) := by
  rw [← D.restrict_col row f.sub hp]
  apply compatible rank hr ∅ h0 _ _ (pre (D.forget row f.sub)) (pre (D.add row f))
    _ _ _ A B ha hb P
  · intro v
    funext M
    change v (D.forget row f.sub (D.add row f M)) = v M
    apply congrArg v
    apply Subtype.ext
    change restrictRows row T (M.val ∪ f.extra) = M.val
    ext e
    simp only [restrictRows,mem_filter,mem_union]
    exact ⟨fun h => h.1.resolve_right (fun he => f.fresh e he h.2),
      fun h => ⟨Or.inl h, D.inside row M Subset.rfl (mem_image_of_mem _ h)⟩⟩
  · intro Q hq
    apply D.restrict_col row f.sub
    by_contra h
    apply hq
    funext M
    exact if_neg (fun hs => h (D.inside row M hs))
  · intro Q _ J hj
    rw [D.specialize_col row f]
    have hlt : rank (J \ f.extra) < rank Q := by
      by_cases he : J \ f.extra = J
      · rwa [he]
      exact (inc (Finset.ssubset_iff_subset_ne.mpr ⟨sdiff_subset,he⟩)).trans hj
    exact subset_span ⟨_,hlt,rfl⟩

/-- Output of the small-set expansion argument. -/
structure Cover (t r : ℕ) where
  sat : ∀ T : Finset R, T.card ≤ r → Nonempty (D.Full row T)
  close : Finset R → Finset R
  large : ∀ S : Finset R, S.card ≤ t → S ⊆ close S
  size : ∀ S : Finset R, S.card ≤ t → 2 * (close S).card ≤ r
  extend : ∀ S : Finset R, S.card ≤ t → ∀ U : Finset R, close S ⊆ U → U.card ≤ r →
    D.Fixed row (close S) U

def Consistent (w : Finset E → F) (t : ℕ) : Prop :=
  w ∅ = 1 ∧ (∀ P, ¬D.ok P → w P = 0) ∧
  ∀ S : Finset R, S.card ≤ t → ∃ T : Finset R, S ⊆ T ∧
    ∃ L : (D.Full row T → F) →ₗ[F] F,
      ∀ P : Finset E, P.image row ⊆ S → w P = L (D.col row F T P)

theorem weights (F : Type*) [Field F] [Fintype E] {t r : ℕ}
    (C : D.Cover row t r) : ∃ w : Finset E → F, D.Consistent row w t := by
  obtain ⟨rank,hr,h0,inc⟩ := ordering E
  have each (T : Finset R) : ∃ L : (D.Full row T → F) →ₗ[F] F,
      T.card ≤ r → Greedy rank (D.col row F T) ∅ L := by
    by_cases h : T.card ≤ r
    · obtain ⟨M⟩ := C.sat T h
      have hon : D.col row F T ∅ ≠ 0 := by
        intro eq
        have he := congrFun eq M
        simp [col,mark] at he
      obtain ⟨L,hL⟩ := exists_greedy F rank hr _ ∅ h0 hon
      exact ⟨L,fun _ => hL⟩
    · exact ⟨0,fun e => (h e).elim⟩
  choose L hL using each
  let w (P : Finset E) :=
    L (C.close (P.image row)) (D.col row F (C.close (P.image row)) P)
  refine ⟨w,?_,?_,?_⟩
  · have hs := C.size ∅ (by simp)
    simp only [w,image_empty]
    exact (hL _ (by omega : (C.close ∅).card ≤ r)).1
  · intro P hp
    have hz (T : Finset R) : D.col row F T P = 0 := by
      funext M
      exact if_neg (fun hh => hp (D.down hh M.property.1))
    simp [w,hz]
  · intro S hs
    refine ⟨C.close S,C.large S hs,L _,?_⟩
    intro P hp
    let A := P.image row
    have ha : A.card ≤ t := (card_le_card hp).trans hs
    let U := C.close A ∪ C.close S
    have sa := C.size A ha
    have ss := C.size S hs
    have small : U.card ≤ r := by
      have h : U.card ≤ (C.close A).card + (C.close S).card := card_union_le _ _
      omega
    let f := C.extend A ha U subset_union_left small
    let g := C.extend S hs U subset_union_right small
    have h1 := D.coherence row f rank hr h0 inc _ _ (hL _ (by omega)) (hL _ small)
      (P := P) (C.large A ha)
    have h2 := D.coherence row g rank hr h0 inc _ _ (hL _ (by omega)) (hL _ small)
      (P := P) (hp.trans (C.large S hs))
    exact h1.trans h2.symm

#print axioms coherence
#print axioms weights

end Family
end EmptySupport
