import Profile
import Mathlib.Data.Fintype.Pi

/-!
A general low-degree family on labelled points. The hypothesis used for
the split is closure under adding the product of one literal and a
function with one less allowed degree. The lemma extracts a subset of
coordinates on which all values can be prescribed simultaneously.
-/
namespace DegreeRows
open Finset
open scoped Classical
noncomputable section
variable {α : Type} {d k : ℕ}

def freeOn (A : (α → Bool) → Prop) (J : Finset α) :=
  ∀ y : α → Bool, ∃ f, A f ∧ ∀ i ∈ J, f i = y i

def labels (x : α → Fin d → Bool) (C : ℕ → (α → Bool) → Prop) :=
  ∀ l (f g : α → Bool), C (l+1) f → C l g → ∀ (j : Fin d) (b : Bool),
    C (l+1) (fun i => if x i j = b then f i ^^ g i else f i)

theorem space {J : Finset α} (x : α → Fin d → Bool)
    (inj : Set.InjOn x ↑J) : J.card ≤ 2^d := by
  have le := card_le_card_of_injOn x (fun _ _ => mem_univ _) inj
  simpa [Fintype.card_fun] using le

theorem pickSide (J : Finset α) (f : α → Bool) :
    ∃ b, #{i ∈ J | f i = b} ≤ #{i ∈ J | f i ≠ b} := by
  by_cases h : #{i ∈ J | f i = false} ≤ #{i ∈ J | f i ≠ false}
  · exact ⟨false,h⟩
  use true
  simpa using (not_le.mp h).le

theorem extract (C : ℕ → (α → Bool) → Prop)
    (constants : ∀ l b, C l (fun _ => b)) (d k : ℕ)
    (x : α → Fin d → Bool) (closed : labels x C) (J : Finset α)
    (inj : Set.InjOn x ↑J) :
    ∃ I ⊆ J, curve d k J.card ≤ I.card ∧ freeOn (C k) I := by
  induction d generalizing J k with
  | zero =>
    have one : J.card ≤ 1 := by simpa using space x inj
    refine ⟨J,Subset.rfl,le_rfl,?_⟩
    intro y
    by_cases h : J.Nonempty
    · obtain ⟨i,hi⟩ := h
      exact ⟨_,constants k (y i),fun j hj => congrArg y (card_le_one.mp one i hi j hj)⟩
    exact ⟨_,constants k false,fun i hi => False.elim (h ⟨i,hi⟩)⟩
  | succ d ih =>
    cases k with
    | zero =>
      by_cases h : J.Nonempty
      · obtain ⟨i,hi⟩ := h
        refine ⟨{i},singleton_subset_iff.mpr hi,?_,?_⟩
        · simp only [card_singleton,Nat.cast_one,curve]; exact min_le_right _ _
        exact fun y => ⟨_,constants 0 (y i),by simp⟩
      rw [not_nonempty_iff_eq_empty.mp h]
      exact ⟨∅,Subset.rfl,by simp [curve],fun _ => ⟨_,constants 0 false,by simp⟩⟩
    | succ k =>
      obtain ⟨b,order⟩ := pickSide J (fun i => x i 0)
      let A := J.filter fun i => x i 0 ≠ b
      let B := J.filter fun i => x i 0 = b
      have dis : Disjoint A B := (disjoint_filter_filter_neg _ _ _).symm
      have all : A ∪ B = J := by rw [union_comm]; exact filter_union_filter_neg_eq _ _
      let z : α → Fin d → Bool := fun i j => x i j.succ
      have drop (D : Finset α) (sub : D ⊆ J) (same : ∀ i ∈ D, ∀ j ∈ D, x i 0 = x j 0) :
          Set.InjOn z ↑D := by
        intro i hi j hj he
        apply inj (sub hi) (sub hj)
        funext l
        exact Fin.cases (same i hi j hj) (fun u => congrFun he u) l
      have ai : Set.InjOn z ↑A := by
        apply drop _ (filter_subset _ _)
        intro i hi j hj
        have l := (mem_filter.mp hi).2
        have r := (mem_filter.mp hj).2
        cases b <;> simp_all only [Bool.not_eq_false,Bool.not_eq_true]
      have bi : Set.InjOn z ↑B :=
        drop _ (filter_subset _ _) fun _ hi _ hj =>
          (mem_filter.mp hi).2.trans (mem_filter.mp hj).2.symm
      have cl : labels z C := fun l f g hf hg j t => closed l f g hf hg j.succ t
      obtain ⟨U,su,cu,fu⟩ := ih (k+1) z cl A ai
      obtain ⟨V,sv,cv,fv⟩ := ih k z cl B bi
      refine ⟨U ∪ V,(union_subset_union su sv).trans (by rw [all]),?_,?_⟩
      · have split := splitRank d k (a := A.card) (b := B.card) (Nat.cast_nonneg _)
          (by exact_mod_cast (show B.card ≤ A.card from order))
          (by exact_mod_cast space z ai)
        have part : J.card = A.card + B.card := all ▸ card_union_of_disjoint dis
        rw [part,card_union_of_disjoint (dis.mono su sv),Nat.cast_add,Nat.cast_add]
        exact split.trans (add_le_add cu cv)
      intro y
      obtain ⟨f,hf,agree⟩ := fu y
      obtain ⟨g,hg,correct⟩ := fv (fun i => f i ^^ y i)
      refine ⟨_,closed k f g hf hg 0 b,?_⟩
      intro i hi
      rcases mem_union.mp hi with h|h
      · rw [if_neg (mem_filter.mp (su h)).2,agree i h]
      rw [if_pos (mem_filter.mp (sv h)).2,correct i h,← Bool.xor_assoc,Bool.xor_self,
        Bool.false_xor]

theorem prescribed (C : ℕ → (α → Bool) → Prop)
    (constants : ∀ l b, C l (fun _ => b)) (x : α → Fin d → Bool) (closed : labels x C)
    (J : Finset α) (inj : Set.InjOn x ↑J) {m : ℕ} (fit : m ≤ d) (cap : J.card ≤ 2^m) :
    ∃ I ⊆ J, dim m k * J.card ≤ 2^m * I.card ∧ freeOn (C k) I := by
  obtain ⟨I,sub,rank,free⟩ := extract C constants d k x closed J inj
  exact ⟨I,sub,fromRank fit cap rank,free⟩

end
end DegreeRows
#print axioms DegreeRows.space
#print axioms DegreeRows.extract
#print axioms DegreeRows.prescribed
