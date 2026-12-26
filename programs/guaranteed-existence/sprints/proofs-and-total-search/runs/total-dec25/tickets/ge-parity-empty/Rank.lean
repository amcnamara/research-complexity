import Graph

open Finset
open scoped Classical
noncomputable section
namespace EmptySupport.Board

variable {R C F : Type*} [DecidableEq R] [DecidableEq C] [Field F]
variable (G : R → Finset C)

omit [DecidableEq R] in
/-- The stronger neighborhood guarantee from the pinned construction
    implies doubling on the longer interval used by the independent proof. -/
lemma twice {s : ℕ}
    (expansion : ∀ A : Finset R, A.card ≤ s → 4 * A.card ≤ (A.biUnion G).card)
    (U : Finset R) (hu : U.card ≤ 2*s) : 2 * U.card ≤ (U.biUnion G).card := by
  by_cases hs : U.card ≤ s
  · have := expansion U hs
    omega
  obtain ⟨A,ha,he⟩ := exists_subset_card_eq (le_of_not_ge hs)
  have h := (expansion A he.le).trans
    (card_le_card (biUnion_subset_biUnion_of_subset_left G ha))
  omega

def named (Z : Finset (R × C)) (a : R) := Z.filter fun e => e.1 = a

def parts (P Z : Finset (R × C)) (a : R) :=
  (Z \ named Z a).powerset.filter (fun T => (family G).ok (P ∪ T))

lemma projected (F : Type*) [Field F] (P Z M : Finset (R × C)) (a : R)
    (hM : (family G).ok M) :
    cube F P Z M =
    ∑ T ∈ parts G P Z a, (-1 : F)^T.card * cube F (P ∪ T) (named Z a) M := by
  have sub : named Z a ⊆ Z := filter_subset _ _
  have split : cube F P Z M =
      cube F P (Z \ named Z a) M * (if Disjoint (named Z a) M then 1 else 0) := by
    by_cases h : Disjoint (named Z a) M
    · have iff : Disjoint Z M ↔ Disjoint (Z \ named Z a) M := by
        constructor
        · exact Disjoint.mono_left sdiff_subset
        · intro h1
          exact (union_sdiff_of_subset sub) ▸ (Finset.disjoint_union_left.mpr ⟨h,h1⟩)
      simp [cube,h,iff]
    · have nd : ¬Disjoint Z M := fun he => h (he.mono_left sub)
      simp [cube,h,nd]
  rw [split, expand, sum_mul, parts, sum_filter]
  refine sum_congr rfl fun T _ => ?_
  by_cases h : (family G).ok (P ∪ T)
  · rw [if_pos h, cube, mul_assoc]
  · have hn : ¬P ∪ T ⊆ M := fun h' => h ((family G).down h' hM)
    rw [if_neg h]
    simp [mark,hn]

lemma price (Q Z : Finset (R × C)) (a : R) :
    (Family.touches Prod.fst a Q (named Z a)).card ≤ Q.card + 1 := by
  have hs : Family.touches Prod.fst a Q (named Z a) ⊆ insert a (Q.image Prod.fst) := by
    intro j hj
    rcases mem_insert.mp hj with he | h
    · exact mem_insert.mpr (Or.inl he)
    obtain ⟨e,he,rfl⟩ := mem_image.mp h
    rcases mem_union.mp he with hq | hz
    · exact mem_insert.mpr (Or.inr (mem_image_of_mem _ hq))
    · exact mem_insert.mpr (Or.inl (mem_filter.mp hz).2)
  exact (card_le_card hs).trans ((card_insert_le _ _).trans (Nat.add_le_add_right card_image_le 1))

/-- The conclusion names a member of the original, unexpanded list.
    M is a matching in its fixed cells, using only edges of G. -/
theorem large_matching [Fintype R] [Fintype C] {s : ℕ}
    (bound : ∀ i, (G i).card ≤ 6)
    (expansion : ∀ A : Finset R, A.card ≤ s → 4 * A.card ≤ (A.biUnion G).card)
    {I : Type*} (u : Finset I) (P Z : I → Finset (R × C)) (i : I → R) (c : I → F)
    (legal : ∀ j ∈ u, ∀ e : R × C, e.1 = i j → e ∈ Z j)
    (identity : ∀ M, (family G).ok M → ∑ j ∈ u, c j * cube F (P j) (Z j) M = 1) :
    ∃ j ∈ u, c j ≠ 0 ∧ ∃ M ⊆ P j ∪ Z j, (family G).ok M ∧ s/5 ≤ M.card := by
  let terms := u.sigma (fun j => parts G (P j) (Z j) (i j))
  let J := (j : I) × Finset (R × C)
  let req (x : J) := P x.1 ∪ x.2
  let ban (x : J) := named (Z x.1) (i x.1)
  let source (x : J) := i x.1
  let coeff (x : J) : F := c x.1 * (-1 : F)^x.2.card
  have valid : ∀ x ∈ terms, ∀ e : R × C, e.1 = source x → e ∈ ban x := by
    intro x hx e h
    exact mem_filter.mpr ⟨legal x.1 (mem_sigma.mp hx).1 e h,h⟩
  have eq (M : Finset (R × C)) (hm : (family G).ok M) :
      (∑ x ∈ terms, coeff x * cube F (req x) (ban x) M) = 1 := by
    rw [← identity M hm,show terms = _ from rfl, sum_sigma]
    refine sum_congr rfl fun j _ => ?_
    rw [projected G F _ _ _ (i j) hm,mul_sum]
    exact sum_congr rfl fun T _ => mul_assoc _ _ _
  obtain ⟨x,hx,hc,high⟩ :=
    many_rows G bound (twice G expansion) terms req ban source coeff valid eq
  obtain ⟨hx,ht⟩ := mem_sigma.mp hx
  obtain ⟨hz,hmatch⟩ := mem_filter.mp ht
  have sub : x.2 ⊆ Z x.1 := (mem_powerset.mp hz).trans sdiff_subset
  have h0 : c x.1 ≠ 0 := fun z => hc (by simp [coeff,z])
  refine ⟨x.1,hx,h0,req x,union_subset_union Subset.rfl sub,hmatch,?_⟩
  have top := price (req x) (Z x.1) (i x.1)
  have large : 2*s / 10 < (req x).card + 1 := high.trans_le top
  omega

#print axioms projected
#print axioms large_matching

end EmptySupport.Board
