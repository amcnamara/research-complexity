import Cubes
import Mathlib.Combinatorics.Hall.Finite
import Mathlib.Data.Fintype.Prod

open Finset
open scoped Classical
noncomputable section
namespace EmptySupport
namespace Board
variable {R C : Type*} [DecidableEq R] [DecidableEq C]
variable (G : R → Finset C)

def family : Family (R × C) where
  ok M := (∀ e ∈ M, e.2 ∈ G e.1) ∧ Set.InjOn Prod.fst (↑M : Set (R × C)) ∧
    Set.InjOn Prod.snd (↑M : Set (R × C))
  down := fun h hM => ⟨fun e he => hM.1 e (h he), hM.2.1.mono h, hM.2.2.mono h⟩

/-- A Hall matching covering the requested rows, avoiding all reserved holes. -/
lemma choose_matching (A : Finset R) (B : Finset C)
    (h : ∀ S ⊆ A, S.card ≤ (S.biUnion G \ B).card) :
    ∃ M, (family G).ok M ∧ M.image Prod.fst = A ∧ ∀ e ∈ M, e.2 ∉ B := by
  let t : ↥A → Finset C := fun i => G i.val \ B
  have hall : ∀ S : Finset ↥A, S.card ≤ (S.biUnion t).card := by
    intro S
    have hs : S.image Subtype.val ⊆ A := by
      intro x hx
      obtain ⟨i,_,rfl⟩ := mem_image.mp hx
      exact i.property
    have c := h _ hs
    rw [card_image_of_injective S Subtype.val_injective] at c
    refine c.trans (card_le_card ?_)
    intro b hb
    obtain ⟨hb,hn⟩ := mem_sdiff.mp hb
    obtain ⟨i,hi,hi'⟩ := mem_biUnion.mp hb
    obtain ⟨j,hj,rfl⟩ := mem_image.mp hi
    exact mem_biUnion.mpr ⟨j,hj,mem_sdiff.mpr ⟨hi',hn⟩⟩
  obtain ⟨f,hf,hf'⟩ := (all_card_le_biUnion_card_iff_existsInjective' t).mp hall
  let M := (univ : Finset ↥A).image (fun i => (i.val,f i))
  have unpack {e : R × C} (he : e ∈ M) : ∃ i : ↥A, (i.val,f i) = e := by
    obtain ⟨i,_,eq⟩ := mem_image.mp he
    exact ⟨i,eq⟩
  refine ⟨M,⟨?_,?_,?_⟩,?_,?_⟩
  · intro e he
    obtain ⟨i,rfl⟩ := unpack he
    exact (mem_sdiff.mp (hf' i)).1
  · intro e he b hb eq
    obtain ⟨i,rfl⟩ := unpack he
    obtain ⟨j,rfl⟩ := unpack hb
    rw [show i = j from Subtype.ext eq]
  · intro e he b hb eq
    obtain ⟨i,rfl⟩ := unpack he
    obtain ⟨j,rfl⟩ := unpack hb
    rw [show i = j from hf eq]
  · ext i
    constructor
    · intro hi
      obtain ⟨e,he,rfl⟩ := mem_image.mp hi
      obtain ⟨j,rfl⟩ := unpack he
      exact j.property
    · intro hi
      let j : ↥A := ⟨i,hi⟩
      exact mem_image.mpr ⟨(i,f j),mem_image.mpr ⟨j,mem_univ _,rfl⟩,rfl⟩
  · intro e he
    obtain ⟨i,rfl⟩ := unpack he
    exact (mem_sdiff.mp (hf' i)).2

lemma join {A B : Finset (R × C)} (ha : (family G).ok A) (hb : (family G).ok B)
    (r : ∀ a ∈ A, ∀ b ∈ B, a.1 ≠ b.1) (c : ∀ a ∈ A, ∀ b ∈ B, a.2 ≠ b.2) :
    (family G).ok (A ∪ B) := by
  refine ⟨fun x hx => (mem_union.mp hx).elim (ha.1 x) (hb.1 x),?_,?_⟩
  · intro x hx y hy eq
    rcases mem_union.mp hx with hx|hx <;> rcases mem_union.mp hy with hy|hy
    · exact ha.2.1 hx hy eq
    · exact (r x hx y hy eq).elim
    · exact (r y hy x hx eq.symm).elim
    · exact hb.2.1 hx hy eq
  · intro x hx y hy eq
    rcases mem_union.mp hx with hx|hx <;> rcases mem_union.mp hy with hy|hy
    · exact ha.2.2 hx hy eq
    · exact (c x hx y hy eq).elim
    · exact (c y hy x hx eq.symm).elim
    · exact hb.2.2 hx hy eq

lemma fixed {T U : Finset R} (le : T ⊆ U)
    (fresh : ∀ S ⊆ U \ T, S.card ≤ (S.biUnion G \ T.biUnion G).card) :
    Nonempty ((family G).Fixed Prod.fst T U) := by
  obtain ⟨B,hb,br,bc⟩ := choose_matching G (U \ T) (T.biUnion G) fresh
  have free (b : R × C) (h : b ∈ B) : b.1 ∉ T := by
    have hm : b.1 ∈ B.image Prod.fst := mem_image_of_mem _ h
    rw [br] at hm
    exact (mem_sdiff.mp hm).2
  refine ⟨⟨le,B,free,?_⟩⟩
  intro A
  have used (a : R × C) (h : a ∈ A.val) : a.1 ∈ T := by
    rw [← A.property.2]
    exact mem_image_of_mem _ h
  constructor
  · refine join G A.property.1 hb ?_ ?_
    · exact fun a ha b hb' eq => free b hb' (eq ▸ used a ha)
    · intro a ha b hb' eq
      exact bc b hb' (mem_biUnion.mpr ⟨a.1,used a ha,eq ▸ A.property.1.1 a ha⟩)
  · rw [image_union,A.property.2,br,union_sdiff_of_subset le]

variable [Fintype R]

/-- Choose a largest set among supersets respecting the neighborhood budget. -/
lemma closure {r : ℕ} (bound : ∀ i, (G i).card ≤ 6)
    (expand : ∀ A : Finset R, A.card ≤ r → 2*A.card ≤ (A.biUnion G).card)
    (S : Finset R) (hs : S.card ≤ r/10) :
    ∃ T : Finset R, S ⊆ T ∧ 2*T.card ≤ r ∧
      ∀ U : Finset R, T ⊆ U → U.card ≤ r → Nonempty ((family G).Fixed Prod.fst T U) := by
  let good (T : Finset R) := S ⊆ T ∧ T.card ≤ r ∧ (T.biUnion G).card ≤ 5*S.card + T.card
  have self : good S := by
    have h : (S.biUnion G).card ≤ ∑ _i ∈ S, (6 : ℕ) :=
      card_biUnion_le.trans (sum_le_sum fun i _ => bound i)
    simp only [sum_const,smul_eq_mul] at h
    exact ⟨Subset.rfl,by omega,by omega⟩
  let choices := (univ : Finset (Finset R)).filter good
  have mem (T : Finset R) : T ∈ choices ↔ good T := by simp [choices]
  obtain ⟨T,ht,hmax⟩ := exists_max_image choices card ⟨S,(mem S).mpr self⟩
  obtain ⟨hsub,ht,hn⟩ := (mem T).mp ht
  have hbig := expand T ht
  refine ⟨T,hsub,by omega,?_⟩
  intro U hu hu'
  refine fixed G hu fun A ha => ?_
  have hdis : Disjoint T A :=
    disjoint_left.mpr fun _ h h' => (mem_sdiff.mp (ha h')).2 h
  have ca := card_union_of_disjoint hdis
  have cu : (T ∪ A).card ≤ r :=
    (card_le_card (union_subset hu (ha.trans sdiff_subset))).trans hu'
  have cn : ((T ∪ A).biUnion G).card ≤
      (T.biUnion G).card + (A.biUnion G \ T.biUnion G).card := by
    refine le_trans (card_le_card ?_) (card_union_le _ _)
    intro x hx
    obtain ⟨i,hi,hi'⟩ := mem_biUnion.mp hx
    by_cases h : x ∈ T.biUnion G
    · exact mem_union_left _ h
    · exact mem_union_right _ (mem_sdiff.mpr ⟨mem_biUnion.mpr
        ⟨i,(mem_union.mp hi).resolve_left (fun h' => h (mem_biUnion.mpr ⟨i,h',hi'⟩)),hi'⟩,h⟩)
  by_contra! bad
  have more : good (T ∪ A) := ⟨hsub.trans subset_union_left,cu,by omega⟩
  have := hmax _ ((mem _).mpr more)
  omega

/-- The sparse-graph step of the support argument. Count only graph literals,
    with a source row counted once. Cells outside the graph are always zero.
    Their source-row zeros may thus be supplied without touching more rows. -/
theorem many_rows {r : ℕ} (bound : ∀ i, (G i).card ≤ 6)
    (expand : ∀ A : Finset R, A.card ≤ r → 2*A.card ≤ (A.biUnion G).card)
    [Fintype C] {F I : Type*} [Field F]
    (s : Finset I) (P Z : I → Finset (R × C)) (i : I → R) (c : I → F)
    (legal : ∀ j ∈ s, ∀ e : R × C, e.1 = i j → e ∈ Z j)
    (identity : ∀ M, (family G).ok M → ∑ j ∈ s, c j * cube F (P j) (Z j) M = 1) :
    ∃ j ∈ s, c j ≠ 0 ∧ r / 10 < (Family.touches Prod.fst (i j) (P j) (Z j)).card := by
  have pick (S : Finset R) : ∃ T : Finset R, S.card ≤ r/10 →
      S ⊆ T ∧ 2*T.card ≤ r ∧
      ∀ U : Finset R, T ⊆ U → U.card ≤ r → Nonempty ((family G).Fixed Prod.fst T U) := by
    by_cases hs : S.card ≤ r/10
    · obtain ⟨T,h⟩ := closure G bound expand S hs
      exact ⟨T,fun _ => h⟩
    · exact ⟨∅,fun h => (hs h).elim⟩
  choose close h using pick
  have sat (T : Finset R) (ht : T.card ≤ r) : Nonempty ((family G).Full Prod.fst T) := by
    have hall (A : Finset R) (ha : A ⊆ T) : A.card ≤ (A.biUnion G \ ∅).card := by
      rw [sdiff_empty]
      have := expand A ((card_le_card ha).trans ht)
      omega
    obtain ⟨M,hm,hr,_⟩ := choose_matching G T ∅ hall
    exact ⟨⟨M,hm,hr⟩⟩
  let cover : (family G).Cover Prod.fst (r/10) r :=
    ⟨sat,close,fun S hs => (h S hs).1,fun S hs => (h S hs).2.1,
      fun S hs U hu hc => Classical.choice ((h S hs).2.2 U hu hc)⟩
  exact (family G).obstruction Prod.fst cover s P Z i c legal identity

#print axioms choose_matching
#print axioms fixed
#print axioms closure
#print axioms many_rows

end Board
end EmptySupport
