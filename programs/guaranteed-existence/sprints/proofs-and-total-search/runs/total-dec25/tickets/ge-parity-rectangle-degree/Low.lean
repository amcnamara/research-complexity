import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Finset.Sum
import Mathlib.Data.Fintype.Prod
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Tactic.Ring

open Finset
open scoped Classical
noncomputable section
namespace Rectangles
variable {I : Type*} [Fintype I] [DecidableEq I]
variable {K : Type*} [CommRing K]

abbrev Board (I : Type*) := I → I → Prop

structure Cube (I : Type*) where
  cells : Finset (I × I)
  want : Board I

namespace Cube
def fits (W : Cube I) (X : Board I) :=
  ∀ a b, (a,b) ∈ W.cells → (X a b ↔ W.want a b)

def value (K : Type*) [CommRing K] (W : Cube I) (X : Board I) : K :=
  if W.fits X then 1 else 0

def has (W : Cube I) (a b : I) (bit : Prop) :=
  (a,b) ∈ W.cells ∧ (W.want a b ↔ bit)

def row (W : Cube I) (a : I) := ∀ b, W.has a b True
def column (W : Cube I) (b : I) := ∀ a, W.has a b False
def checker (W : Cube I) :=
  ∃ a b c d, W.has a c True ∧ W.has a d False ∧ W.has b c False ∧ W.has b d True
def legal (W : Cube I) :=
  (∃ a, W.row a) ∨ (∃ b, W.column b) ∨ W.checker

omit [Fintype I] [DecidableEq I] in
lemma read {W : Cube I} {X : Board I} (h : W.fits X) {a b : I} {p : Prop}
    (f : W.has a b p) : X a b ↔ p := (h _ _ f.1).trans f.2

omit [Fintype I] [DecidableEq I] in
lemma agree (K : Type*) [CommRing K] (W : Cube I) {X Y : Board I}
    (h : ∀ a b, (a,b) ∈ W.cells → (X a b ↔ Y a b)) :
    W.value K X = W.value K Y := by
  have he : W.fits X ↔ W.fits Y :=
    ⟨fun f a b e => (h a b e).symm.trans (f a b e),
     fun f a b e => (h a b e).trans (f a b e)⟩
  simp only [value,he]

end Cube

omit [Fintype I] in
lemma cancel (S : Finset I) {i : I} (hi : i ∈ S) (f : Finset I → K)
    (h : ∀ U ⊆ S.erase i, f (insert i U) = f U) :
    (∑ U ∈ S.powerset, (-1:K)^U.card * f U) = 0 := by
  let A := (S.erase i).powerset
  have hn (U : Finset I) (hu : U ∈ A) : i ∉ U :=
    fun e => (mem_erase.mp (mem_powerset.mp hu e)).1 rfl
  have dis : Disjoint A (A.image (insert i)) := by
    refine disjoint_left.mpr fun U hu hv => ?_
    obtain ⟨V,_,rfl⟩ := mem_image.mp hv
    exact hn _ hu (mem_insert_self _ _)
  have inj : Set.InjOn (insert i) (↑A : Set (Finset I)) := by
    intro U hu V hv he
    have e := congrArg (fun T : Finset I => T.erase i) he
    simpa [hn U hu,hn V hv] using e
  have eq : S.powerset = A ∪ A.image (insert i) := by
    rw [← powerset_insert,insert_erase hi]
  rw [eq,sum_union dis,sum_image inj,← sum_add_distrib]
  refine sum_eq_zero fun U hu => ?_
  rw [h _ (mem_powerset.mp hu),card_insert_of_not_mem (hn U hu),pow_succ]
  ring

def top (p : I) (U : Finset I) : Board I := fun a b => if b = p then a ∉ U else True

def sample (p i : I) (U V : Finset I) : Board I :=
  fun a b => if b = p then a ∉ U else a = i ∨ b ∉ V

def small (p : I) := (univ.erase p).powerset

def signSum (s : Finset (Finset I)) (f : Finset I → K) :=
  ∑ U ∈ s, (-1:K)^U.card * f U

def test (p : I) (f : Board I → K) :=
  signSum ((univ : Finset I).powerset.erase univ) (fun U => f (top p U)) +
  ∑ i, signSum ((small p).erase ∅) (fun V =>
    signSum (small i) (fun U => f (sample p i U V)))

lemma total (K : Type*) [CommRing K] (p : I) :
    test p (fun _ => (1:K)) = -((-1:K)^(Fintype.card I)) := by
  have h := cancel (univ : Finset I) (mem_univ p) (fun _ => (1:K)) (by simp)
  have first := sum_erase_add (univ : Finset I).powerset
    (fun U => (-1:K)^U.card * 1) (mem_powerset.mpr (Subset.refl univ))
  rw [h] at first
  simp only [card_univ,mul_one] at first
  unfold test signSum
  rw [show (∑ i, ∑ V ∈ (small p).erase ∅, (-1:K)^V.card *
      ∑ U ∈ small i, (-1:K)^U.card * 1) = 0 from ?_,add_zero]
  · simpa only [mul_one] using eq_neg_of_add_eq_zero_left first
  refine sum_eq_zero fun i _ => sum_eq_zero fun V hv => ?_
  obtain ⟨hne,hv⟩ := mem_erase.mp hv
  obtain ⟨j,hj⟩ := nonempty_iff_ne_empty.mpr hne
  have hne' := (mem_erase.mp (mem_powerset.mp hv hj)).1
  have hh : ∃ a : I, a ≠ i := by
    by_cases he : i = p
    · exact ⟨j,he.symm ▸ hne'⟩
    exact ⟨p,Ne.symm he⟩
  obtain ⟨a,ha⟩ := hh
  have k := cancel (univ.erase i) (mem_erase.mpr ⟨ha,mem_univ a⟩)
    (fun _ => (1:K)) (by simp)
  rw [small,k,mul_zero]

lemma row_test (K : Type*) [CommRing K] (p : I) (W : Cube I) {i : I} (hi : W.row i) :
    test p (W.value K) =
      signSum (small p) (fun V => signSum (small i) (fun U => W.value K (sample p i U V))) := by
  have eq : signSum ((univ : Finset I).powerset.erase univ) (fun U => W.value K (top p U)) =
      signSum (small i) (fun U => W.value K (sample p i U ∅)) := by
    have bot : ∀ U, sample p i U ∅ = top p U := by
      intro U
      funext a b
      simp [sample,top]
    simp only [bot,signSum]
    symm
    refine sum_subset ?_ ?_
    · intro U hU
      have hs := mem_powerset.mp hU
      refine mem_erase.mpr ⟨?_, mem_powerset.mpr (subset_univ U)⟩
      rintro rfl
      exact (mem_erase.mp (hs (mem_univ i))).1 rfl
    · intro U _ hu
      have hm : i ∈ U := by
        by_contra hn
        exact hu (mem_powerset.mpr (fun a ha => mem_erase.mpr
          ⟨fun e => hn (e ▸ ha),mem_univ _⟩))
      have hno : ¬W.fits (top p U) := by
        intro f
        exact (show i ∉ U by simpa [top] using (Cube.read f (hi p)).mpr trivial) hm
      simp [Cube.value,hno]
  unfold test
  rw [eq,sum_eq_single_of_mem i (mem_univ _)]
  · unfold signSum
    rw [add_comm]
    have e := sum_erase_add (small p) (fun V => (-1:K)^V.card *
      ∑ U ∈ small i, (-1:K)^U.card * W.value K (sample p i U V)) (empty_mem_powerset _)
    simpa only [card_empty,pow_zero,one_mul] using e
  · intro j _ hne
    refine sum_eq_zero fun V hv => ?_
    obtain ⟨hne',hv⟩ := mem_erase.mp hv
    obtain ⟨a,ha⟩ := nonempty_iff_ne_empty.mpr hne'
    have hp := (mem_erase.mp (mem_powerset.mp hv ha)).1
    have zero (U : Finset I) : W.value K (sample p j U V) = 0 := by
      refine if_neg fun f => ?_
      have h := (Cube.read f (hi a)).mpr trivial
      simp [sample,hp,hne.symm,ha] at h
    simp [signSum,zero]


omit [Fintype I] in
lemma no_other (K : Type*) [CommRing K] (p i : I) (U V : Finset I) (hi : i ∉ U)
    (W : Cube I) (hW : (∃ b, W.column b) ∨ W.checker) :
    W.value K (sample p i U V) = 0 := by
  refine if_neg fun f => ?_
  have wins (d : I) : sample p i U V i d := by simp [sample,hi]
  rcases hW with ⟨b,h⟩ | ⟨a,b,c,d,ac,ad,bc,bd⟩
  · exact (Cube.read f (h i)).mp (wins b)
  · have ha : a ≠ i := fun e => (Cube.read f ad).mp (e.symm ▸ wins d)
    have hb : b ≠ i := fun e => (Cube.read f bc).mp (e.symm ▸ wins c)
    have hc : c = p := by
      by_contra h
      apply (Cube.read f bc).mp
      simpa [sample,h,ha,hb] using (Cube.read f ac).mpr trivial
    apply (Cube.read f ad).mp
    by_cases hd : d = p
    · rw [hd.trans hc.symm]
      exact (Cube.read f ac).mpr trivial
    simpa [sample,hd,ha,hb] using (Cube.read f bd).mpr trivial

lemma other_test (K : Type*) [CommRing K] (p : I) (W : Cube I)
    (hW : (∃ b, W.column b) ∨ W.checker) : test p (W.value K) = 0 := by
  unfold test
  refine (congrArg₂ (· + ·) ?_ (sum_eq_zero fun i _ => sum_eq_zero fun V _ => ?_)).trans (zero_add (0:K))
  · refine sum_eq_zero fun U hu => ?_
    have hex : ∃ i, i ∉ U := by
      by_contra! h
      exact (mem_erase.mp hu).1 (eq_univ_of_forall h)
    obtain ⟨i,hi⟩ := hex
    have eq : top p U = sample p i U ∅ := by funext a b; simp [sample,top]
    simp only [eq,no_other K p i U ∅ hi W hW,mul_zero]
  · suffices signSum (small i) (fun U => W.value K (sample p i U V)) = 0 by
      exact mul_eq_zero_of_right _ this
    refine sum_eq_zero fun U hu => ?_
    have hi : i ∉ U := fun e => (mem_erase.mp (mem_powerset.mp hu e)).1 rfl
    simp only [no_other K p i U V hi W hW,mul_zero]


lemma missing (p : I) (W : Cube I) {i : I} (hi : W.row i)
    (h : W.cells.card < 3 * Fintype.card I - 2) :
    (∃ a ∈ univ.erase i, (a,p) ∉ W.cells) ∨
    (∃ b ∈ univ.erase p, ∀ a, a ≠ i → (a,b) ∉ W.cells) := by
  let R := univ.image (Prod.mk i : I → I × I)
  have hs : R ⊆ W.cells := by
    intro e he
    obtain ⟨b,_,rfl⟩ := mem_image.mp he
    exact (hi b).1
  have hr : R.card = Fintype.card I := by
    unfold R
    rw [card_image_of_injective,card_univ]
    intro x y he
    exact congrArg Prod.snd he
  let bit : I × I → I ⊕ I := fun e => if e.2 = p then .inl e.1 else .inr e.2
  have lt : ((W.cells \ R).image bit).card <
      ((univ.erase i).disjSum (univ.erase p)).card := by
    rw [card_disjSum,card_erase_of_mem (mem_univ i),card_erase_of_mem (mem_univ p),card_univ]
    have ht := card_sdiff_add_card_eq_card hs
    have bound : ((W.cells \ R).image bit).card ≤ (W.cells \ R).card := card_image_le
    omega
  obtain ⟨x,hx,miss⟩ := exists_mem_not_mem_of_card_lt_card lt
  have out (a b : I) (ha : a ≠ i) : (a,b) ∉ R := by
    intro mem
    obtain ⟨_,_,he⟩ := mem_image.mp mem
    exact ha (congrArg Prod.fst he.symm)
  rcases mem_disjSum.mp hx with ⟨a,ha,rfl⟩ | ⟨b,hb,rfl⟩
  · left
    exact ⟨a,ha,fun he => miss (mem_image.mpr ⟨(a,p),mem_sdiff.mpr
      ⟨he,out a p (mem_erase.mp ha).1⟩,by simp [bit]⟩)⟩
  · right
    exact ⟨b,hb,fun a ha he => miss (mem_image.mpr ⟨(a,b),mem_sdiff.mpr
      ⟨he,out a b ha⟩,by simp [bit,(mem_erase.mp hb).1]⟩)⟩


lemma annihilate (K : Type*) [CommRing K] (p : I) (W : Cube I) (hW : W.legal)
    (h : W.cells.card < 3 * Fintype.card I - 2) : test p (W.value K) = 0 := by
  rcases hW with ⟨i,hi⟩ | hW
  · rw [row_test K p W hi]
    rcases missing p W hi h with ⟨a,ha,hm⟩ | ⟨b,hb,hm⟩
    · refine sum_eq_zero fun V _ => mul_eq_zero_of_right _ ?_
      apply cancel _ ha
      intro U _
      apply Cube.agree
      intro x y he
      by_cases hy : y = p
      · subst y
        have hx : x ≠ a := fun e => hm (e ▸ he)
        simp [sample,hx]
      simp [sample,hy]
    · apply cancel _ hb
      intro V _
      refine sum_congr rfl fun U _ => congrArg (_ * ·) ?_
      apply Cube.agree
      intro x y he
      by_cases hx : x = i
      · simp [sample,hx]
      have hy : y ≠ b := fun e => hm x hx (e ▸ he)
      simp [sample,hy]
  · exact other_test K p W hW

variable {J : Type*}
omit [Fintype I] [DecidableEq I] in
lemma sign_linear (S : Finset (Finset I)) (s : Finset J) (c : J → K)
    (F : J → Finset I → K) :
    signSum S (fun U => ∑ j ∈ s, c j * F j U) = ∑ j ∈ s, c j * signSum S (F j) := by
  simp only [signSum,Finset.mul_sum]
  rw [sum_comm]
  exact sum_congr rfl fun _ _ => sum_congr rfl fun _ _ => mul_left_comm _ _ _

lemma test_linear (p : I) (s : Finset J) (c : J → K) (F : J → Board I → K) :
    test p (fun X => ∑ j ∈ s, c j * F j X) = ∑ j ∈ s, c j * test p (F j) := by
  unfold test
  rw [sign_linear _ s c (fun j U => F j (top p U))]
  have eq (i : I) :
      signSum ((small p).erase ∅) (fun V => signSum (small i)
        (fun U => ∑ j ∈ s, c j * F j (sample p i U V))) =
      ∑ j ∈ s, c j * signSum ((small p).erase ∅) (fun V =>
        signSum (small i) (fun U => F j (sample p i U V))) := by
    simp_rw [fun V => sign_linear (small i) s c (fun j U => F j (sample p i U V))]
    exact sign_linear _ s c (fun j V => signSum (small i) (fun U => F j (sample p i U V)))
  simp_rw [eq]
  rw [sum_comm (s := (univ : Finset I)),← sum_add_distrib]
  refine sum_congr rfl fun j _ => ?_
  rw [mul_add,Finset.mul_sum]

theorem lower [Nontrivial K] (p : I) (s : Finset J) (c : J → K) (W : J → Cube I)
    (hw : ∀ j ∈ s, (W j).legal)
    (h : ∀ X, (∑ j ∈ s, c j * (W j).value K X) = 1) :
    ∃ j ∈ s, c j ≠ 0 ∧ 3 * Fintype.card I - 2 ≤ (W j).cells.card := by
  by_contra! bad
  have eq := test_linear p s c (fun j => (W j).value K)
  simp_rw [h] at eq
  rw [total,sum_eq_zero] at eq
  · have unit (n : ℕ) : (-1:K)^n ≠ 0 := by
      induction n with
      | zero => simp
      | succ n ih => simp [pow_succ,ih]
    exact neg_ne_zero.mpr (unit _) eq
  intro j hj
  by_cases hc : c j = 0
  · rw [hc,zero_mul]
  rw [annihilate K p _ (hw j hj) (bad j hj hc),mul_zero]

#print axioms total
#print axioms row_test
#print axioms annihilate
#print axioms lower

end Rectangles
