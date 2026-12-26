import Mathlib.Algebra.BigOperators.Group.Finset.Powerset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Finset.Prod
import Mathlib.Data.Sym.Card
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring

/-!
Lower bounds for one fixed rectangular identity over real coefficients.
A matrix is a set of its one cells. In the weight calculation Z denotes
the complementary set of zero cells. P and Q are positive and negative
literal masks. The two principal results are rowLower and topLower.

The extra neighbor in Good accounts for the designated all-one row.
This lets all tests use the same full labeled matrix.
-/

namespace Columns
open Finset
open scoped Classical
variable {I J : Type} [DecidableEq I] [DecidableEq J]
abbrev Mask (I J : Type) := Finset (I × J)

def nbr (A : Mask I J) (U : Finset J) :=
  (A.filter fun e => e.2 ∈ U).image Prod.fst

lemma memNbr {A : Mask I J} {U : Finset J} {i : I} :
    i ∈ nbr A U ↔ ∃ j ∈ U, (i,j) ∈ A := by
  simp only [nbr, mem_image, mem_filter, Prod.exists]
  constructor
  · rintro ⟨x,y,⟨h,k⟩,e⟩
    exact ⟨y,k,e ▸ h⟩
  · rintro ⟨y,h,e⟩
    exact ⟨i,y,⟨e,h⟩,rfl⟩

lemma grows {A B : Mask I J} (h : A ⊆ B) (U : Finset J) :
    nbr A U ⊆ nbr B U := by
  intro i hi
  obtain ⟨j,hj,e⟩ := memNbr.mp hi
  exact memNbr.mpr ⟨j,hj,h e⟩

/-- With a fixed full row this is the test on the other rows with one spare. -/
def Good (u : J → ℕ) (A : Mask I J) :=
  ∀ U : Finset J, U.Nonempty → (∑ j ∈ U, u j) + 2 ≤ (nbr A U).card

lemma monotone {u : J → ℕ} {A B : Mask I J} (h : A ⊆ B) (g : Good u A) :
    Good u B := fun U hU => (g U hU).trans (card_le_card (grows h U))

lemma unionNbr (A : Mask I J) (U V : Finset J) :
    nbr A (U ∪ V) ⊆ nbr A U ∪ nbr A V := by
    intro i hi
    obtain ⟨j,hj,e⟩ := memNbr.mp hi
    rcases mem_union.mp hj with h | h
    · exact mem_union.mpr (Or.inl (memNbr.mpr ⟨j,h,e⟩))
    · exact mem_union.mpr (Or.inr (memNbr.mpr ⟨j,h,e⟩))

variable {p q r : I} {c d : J} {A : Mask I J} {u : J → ℕ}

/-- If a column set contains both corners or neither, adding the cross
    edges cannot change its neighbors. -/
lemma unchanged (hp : (p,c) ∈ A) (hq : (q,d) ∈ A) {U : Finset J}
    (same : c ∈ U ↔ d ∈ U) :
    nbr (insert (q,c) (insert (p,d) A)) U ⊆ nbr A U := by
  intro i hi
  obtain ⟨j,hj,e⟩ := memNbr.mp hi
  rcases mem_insert.mp e with e | e
  · obtain ⟨rfl,rfl⟩ := Prod.mk.inj e
    exact memNbr.mpr ⟨_,same.mp hj,hq⟩
  rcases mem_insert.mp e with e | e
  · obtain ⟨rfl,rfl⟩ := Prod.mk.inj e
    exact memNbr.mpr ⟨_,same.mpr hj,hp⟩
  exact memNbr.mpr ⟨j,hj,e⟩

lemma old (hp : (p,c) ∈ A) (hq : (q,d) ∈ A)
    (ok : Good u (insert (q,c) (insert (p,d) A))) {U : Finset J}
    (hU : U.Nonempty) (same : c ∈ U ↔ d ∈ U) :
    (∑ j ∈ U, u j) + 2 ≤ (nbr A U).card :=
  (ok U hU).trans (card_le_card (unchanged hp hq same))

lemma outside {U : Finset J} (no : d ∉ U) :
    nbr (insert (p,d) A) U ⊆ nbr A U := by
  intro i hi
  obtain ⟨j,hj,e⟩ := memNbr.mp hi
  rcases mem_insert.mp e with e | e
  · exact False.elim (no ((Prod.mk.inj e).2 ▸ hj))
  · exact memNbr.mpr ⟨j,hj,e⟩

lemma bothPass (hp : (p,c) ∈ A) (hq : (q,d) ∈ A)
    (left : Good u (insert (p,d) A)) (right : Good u (insert (q,c) A)) :
    Good u A := by
  intro U hU
  by_cases hd : d ∈ U
  · by_cases hc : c ∈ U
    · exact old hp hq (monotone (subset_insert _ _) left) hU (iff_of_true hc hd)
    · exact (right U hU).trans (card_le_card (outside hc))
  · exact (left U hU).trans (card_le_card (outside hd))

lemma defect (hp : (p,c) ∈ A) (hq : (q,d) ∈ A)
    (ok : Good u (insert (q,c) (insert (p,d) A))) (bad : ¬ Good u (insert (p,d) A)) :
    ∃ U : Finset J, c ∈ U ∧ d ∉ U ∧ (nbr A U).card ≤ (∑ j ∈ U, u j) + 1 := by
  unfold Good at bad
  obtain ⟨U,bad⟩ := not_forall.mp bad
  obtain ⟨hu,fail⟩ := Classical.not_imp.mp bad
  have hc : c ∈ U := by
    by_contra no
    exact fail ((ok U hu).trans (card_le_card (outside no)))
  have hd : d ∉ U := by
    intro he
    exact fail ((old hp hq ok hu (iff_of_true hc he)).trans
      (card_le_card (grows (subset_insert _ _) _)))
  have le := card_le_card (grows (subset_insert (p,d) A) U)
  exact ⟨U,hc,hd,by omega⟩

def Full (A : Mask I J) (r : I) := ∀ j, (r,j) ∈ A

lemma onePass (hp : (p,c) ∈ A) (hq : (q,d) ∈ A) (anchor : Full A r)
    (ok : Good u (insert (q,c) (insert (p,d) A))) :
    Good u (insert (p,d) A) ∨ Good u (insert (q,c) A) := by
  by_contra bad
  obtain ⟨left,right⟩ := not_or.mp bad
  obtain ⟨U,hc,nd,low⟩ := defect hp hq ok left
  rw [insert_comm] at ok
  obtain ⟨V,hd,nc,low'⟩ := defect hq hp ok right
  have hu := mem_union_left V hc
  have hv := mem_union_right U hd
  have hi := old hq hp ok ⟨c,hu⟩ (iff_of_true hv hu)
  have link : (nbr A U ∩ nbr A V).card ≥ (∑ j ∈ U ∩ V, u j) + 1 := by
    by_cases h : (U ∩ V).Nonempty
    · have same : d ∈ U ∩ V ↔ c ∈ U ∩ V := by simp [nd,nc]
      have pass := old hq hp ok h same
      have sub : nbr A (U ∩ V) ⊆ nbr A U ∩ nbr A V := by
        intro i hh
        obtain ⟨j,hj,e⟩ := memNbr.mp hh
        exact mem_inter.mpr ⟨memNbr.mpr ⟨j,(mem_inter.mp hj).1,e⟩,
          memNbr.mpr ⟨j,(mem_inter.mp hj).2,e⟩⟩
      have le := card_le_card sub
      omega
    · rw [not_nonempty_iff_eq_empty.mp h, sum_empty, zero_add]
      exact card_pos.mpr ⟨r, mem_inter.mpr
        ⟨memNbr.mpr ⟨c,hc,anchor c⟩,memNbr.mpr ⟨d,hd,anchor d⟩⟩⟩
  have upper := card_le_card (unionNbr A U V)
  have count := card_union_add_card_inter (nbr A U) (nbr A V)
  have add := sum_union_inter (s₁ := U) (s₂ := V) (f := u)
  omega

noncomputable def H (u : J → ℕ) (A : Mask I J) : ℝ := if Good u A then 1 else 0

theorem cancel (hp : (p,c) ∈ A) (hq : (q,d) ∈ A) (anchor : Full A r) (u : J → ℕ) :
    H u A - H u (insert (p,d) A) - H u (insert (q,c) A) +
      H u (insert (q,c) (insert (p,d) A)) = 0 := by
  have l : Good u (insert (p,d) A) → Good u (insert (q,c) (insert (p,d) A)) :=
    monotone (subset_insert _ _)
  have right : Good u (insert (q,c) A) → Good u (insert (q,c) (insert (p,d) A)) := by
    rw [insert_comm]
    exact monotone (subset_insert _ _)
  by_cases he : Good u (insert (p,d) A)
  · by_cases hf : Good u (insert (q,c) A)
    · simp [H, he, hf, bothPass hp hq he hf, l he]
    · have no : ¬ Good u A := fun ok => hf (monotone (subset_insert _ _) ok)
      simp [H, he, hf, no, l he]
  · have no : ¬ Good u A := fun ok => he (monotone (subset_insert _ _) ok)
    by_cases hf : Good u (insert (q,c) A)
    · simp [H, he, hf, no, right hf]
    · have fail : ¬ Good u (insert (q,c) (insert (p,d) A)) :=
        fun h => hf ((onePass hp hq anchor h).resolve_left he)
      simp [H, he, hf, no, fail]

section Weights
variable {E Y : Type} [DecidableEq E] [Fintype Y]

noncomputable def box (w : Y → ℝ) (x : Y → Finset E) (P Q : Finset E) :=
  ∑ y, if P ⊆ x y ∧ Disjoint Q (x y) then w y else 0

lemma boxStep (w : Y → ℝ) (x : Y → Finset E) (P Q : Finset E) (e : E) :
    box w x P (insert e Q) = box w x P Q - box w x (insert e P) Q := by
  unfold box
  rw [← sum_sub_distrib]
  refine sum_congr rfl fun y _ => ?_
  by_cases h : e ∈ x y <;> simp [disjoint_insert_left, insert_subset_iff, h, and_comm]

lemma expand (w : Y → ℝ) (x : Y → Finset E) (P Q : Finset E) :
    box w x P Q = ∑ B ∈ Q.powerset, (-1:ℝ)^B.card * box w x (P ∪ B) ∅ := by
  induction Q using Finset.induction_on generalizing P with
  | empty => simp
  | @insert e Q he ih =>
    rw [boxStep, ih P, ih (insert e P), sum_powerset_insert he, sub_eq_add_neg,
      ← sum_neg_distrib]
    congr 1
    refine sum_congr rfl fun B hb => ?_
    have miss : e ∉ B := fun h => he (mem_powerset.mp hb h)
    rw [card_insert_of_not_mem miss, pow_succ, insert_union, union_insert]
    ring

/-- Powerset involution, adapted from ge-order-rectangles/Matching.lean
    at 5a2aeca486130796e2b1f137203e01d8fac027d5. -/
lemma inversion (V : Finset E) (g : Finset E → ℝ) :
    (∑ S ∈ V.powerset, (-1:ℝ)^S.card * ∑ B ∈ S.powerset, g B) =
    (-1:ℝ)^V.card * g V := by
  induction V using Finset.induction_on generalizing g with
  | empty => simp
  | @insert e s he ih =>
    rw [sum_powerset_insert he, ← sum_add_distrib]
    calc
      _ = -∑ B ∈ s.powerset, (-1:ℝ)^B.card *
          ∑ L ∈ B.powerset, g (insert e L) := by
            rw [← sum_neg_distrib]
            refine sum_congr rfl ?_
            intro B hB
            have hb : e ∉ B := fun h => he (mem_powerset.mp hB h)
            rw [sum_powerset_insert hb, card_insert_of_not_mem hb, pow_succ]
            ring
      _ = _ := by
        rw [ih (fun L => g (insert e L)), card_insert_of_not_mem he, pow_succ]
        ring

variable [Fintype E]

/-- A point is indexed by the cells set to zero. -/
noncomputable def wt (F : Finset E → ℝ) (Z : Finset E) : ℝ :=
  (-1:ℝ)^Z.card * ∑ S ∈ Z.powerset, (-1:ℝ)^S.card * F Sᶜ

lemma moment (F : Finset E → ℝ) (P : Finset E) :
    box (wt F) (fun Z => Zᶜ) P ∅ = F P := by
  have eq : univ.filter (fun Z : Finset E => P ⊆ Zᶜ ∧ Disjoint (∅ : Finset E) Zᶜ) =
      Pᶜ.powerset := by
    ext Z
    simp only [mem_filter, mem_univ, true_and, disjoint_empty_left, and_true, mem_powerset]
    constructor
    · exact fun h e he => mem_compl.mpr fun hp => mem_compl.mp (h hp) he
    · exact fun h e he => mem_compl.mpr fun hp => mem_compl.mp (h hp) he
  unfold box
  rw [← sum_filter, eq]
  unfold wt
  rw [inversion (Pᶜ) (fun S => (-1:ℝ)^S.card * F Sᶜ), ← mul_assoc, ← mul_pow]
  simp

lemma point (w : Finset E → ℝ) (Z : Finset E) :
    box w (fun Y => Yᶜ) Zᶜ Z = w Z := by
  unfold box
  rw [sum_eq_single_of_mem Z (mem_univ Z)]
  · exact if_pos ⟨Subset.rfl, disjoint_left.mpr (fun _ h a => mem_compl.mp a h)⟩
  · intro Y _ ne
    apply if_neg
    rintro ⟨h,k⟩
    apply ne
    refine Subset.antisymm ?_ ?_
    · intro e he
      apply Classical.byContradiction
      intro missing
      exact mem_compl.mp (h (mem_compl.mpr missing)) he
    · intro e he
      apply Classical.byContradiction
      intro missing
      exact disjoint_left.mp k he (mem_compl.mpr missing)

end Weights

variable [Fintype I] [Fintype J]

noncomputable def test (u : J → ℕ) (P Q : Mask I J) : ℝ :=
  box (wt (H u)) (fun Y => Yᶜ) P Q

lemma mixed (u : J → ℕ) (P Q : Mask I J) :
    test u P Q = ∑ B ∈ Q.powerset, (-1:ℝ)^B.card * H u (P ∪ B) := by
  rw [test, expand]
  simp_rw [moment]

lemma rectZero (hp : (p,c) ∈ A) (hq : (q,d) ∈ A) (anchor : Full A r)
    (u : J → ℕ) (Q : Mask I J) :
    test u A (insert (p,d) (insert (q,c) Q)) = 0 := by
  have step (E R : Mask I J) (e : I × J) :
      test u E (insert e R) = test u E R - test u (insert e E) R :=
    boxStep _ _ _ _ _
  rw [step, step, step]
  simp only [mixed, ← sum_sub_distrib]
  apply sum_eq_zero
  intro B _
  have first : (p,c) ∈ A ∪ B := mem_union_left _ hp
  have second : (q,d) ∈ A ∪ B := mem_union_left _ hq
  have root : Full (A ∪ B) r := fun j => mem_union_left _ (anchor j)
  simp only [insert_union, ← mul_sub]
  rw [show H u (A ∪ B) - H u (insert (q,c) (A ∪ B)) -
          (H u (insert (p,d) (A ∪ B)) - H u (insert (q,c) (insert (p,d) (A ∪ B)))) =
          H u (A ∪ B) - H u (insert (p,d) (A ∪ B)) - H u (insert (q,c) (A ∪ B)) +
          H u (insert (q,c) (insert (p,d) (A ∪ B))) by ring,
      cancel first second root, mul_zero]

def Alt (P Q : Mask I J) :=
  ∃ p q c d, (p,c) ∈ P ∧ (q,d) ∈ P ∧ (p,d) ∈ Q ∧ (q,c) ∈ Q

lemma zeroAtom {Z : Mask I J} (anchor : Full Zᶜ r)
    (alts : Alt Zᶜ Z) (u : J → ℕ) : wt (H u) Z = 0 := by
  obtain ⟨p,q,c,d,hp,hq,he,hf⟩ := alts
  have z := rectZero hp hq anchor u Z
  rw [insert_eq_of_mem hf, insert_eq_of_mem he, test, point] at z
  exact z

noncomputable def winset (X : Mask I J) := univ.filter (Full X)
def rows (J : Type) [Fintype J] (S : Finset I) := S ×ˢ (univ : Finset J)

omit [DecidableEq I] [DecidableEq J] in
lemma contains (X : Mask I J) (S : Finset I) :
    S ⊆ winset X ↔ rows J S ⊆ X := by
  constructor
  · intro h
    rintro ⟨i,j⟩ e
    exact (mem_filter.mp (h (mem_product.mp e).1)).2 j
  · intro h i hi
    exact mem_filter.mpr ⟨mem_univ _,fun j => h (mem_product.mpr ⟨hi,mem_univ j⟩)⟩

lemma rowTest [Nonempty J] (total : (∑ j, u j) + 2 = Fintype.card I) (S : Finset I) :
    H u (rows J S) = if S = univ then 1 else 0 := by
  have iffFull : Good u (rows J S) ↔ S = univ := by
    constructor
    · intro h
      have pass := h univ univ_nonempty
      have sub : nbr (rows J S) univ ⊆ S := by
        intro i hi
        obtain ⟨j,_,e⟩ := memNbr.mp hi
        exact (mem_product.mp e).1
      rw [total] at pass
      exact eq_univ_of_card S (le_antisymm (card_le_univ S) (pass.trans (card_le_card sub)))
    · rintro rfl U ⟨j,hj⟩
      have le : ∑ k ∈ U, u k ≤ ∑ k, u k :=
        sum_le_sum_of_subset_of_nonneg (subset_univ _) (fun _ _ _ => Nat.zero_le _)
      have inc : (univ : Finset I) ⊆ nbr (rows J univ) U := by
        intro i hi
        exact memNbr.mpr ⟨j,hj,mem_product.mpr ⟨hi,mem_univ _⟩⟩
      have bound := card_le_card inc
      rw [card_univ] at bound
      omega
  simp only [H, iffFull]

lemma rowMoment (u : J → ℕ) (S : Finset I) :
    box (wt (H u)) (fun Z => winset Zᶜ) S ∅ = H u (rows J S) := by
  rw [← moment (H u) (rows J S)]
  simp only [box, contains,disjoint_empty_left]

lemma normalize [Nonempty I] [Nonempty J] (total : (∑ j, u j) + 2 = Fintype.card I) :
    (∑ Z : Mask I J, if (winset Zᶜ).Nonempty then wt (H u) Z else 0) =
      -(-1:ℝ)^(Fintype.card I) := by
  let w : Mask I J → ℝ := wt (H u)
  let x := fun Z : Mask I J => winset Zᶜ
  have all : box w x ∅ ∅ = 0 := by
    rw [rowMoment, rowTest total]
    simp [univ_nonempty.ne_empty.symm]
  have none : box w x ∅ univ = (-1:ℝ)^(Fintype.card I) := by
    rw [expand]
    simp only [w, x, rowMoment, rowTest total, empty_union]
    simp [mul_ite]
  rw [show -(-1:ℝ)^(Fintype.card I) = box w x ∅ ∅ - box w x ∅ univ by rw [all,none,zero_sub], box, box, ← sum_sub_distrib]
  apply sum_congr rfl
  intro Z _
  by_cases e : x Z = ∅
  · change (if (x Z).Nonempty then w Z else 0) = _
    simp [e]
  · change (if (x Z).Nonempty then w Z else 0) = _
    have ne := nonempty_iff_ne_empty.mpr e
    have nd : ¬ Disjoint (univ : Finset I) (x Z) := by
      obtain ⟨i,hi⟩ := ne
      exact fun h => disjoint_left.mp h (mem_univ i) hi
    simp [ne, nd]

def Legal (P Q : Mask I J) :=
  (∃ i, Full P i) ∨ (∃ j, ∀ i, (i,j) ∈ Q) ∨ Alt P Q

noncomputable def respond (u : J → ℕ) (P Q : Mask I J) :=
  if ∃ i, Full P i then test u P Q else 0

def Hit (P Q Z : Mask I J) := P ⊆ Zᶜ ∧ Disjoint Q Zᶜ

noncomputable def reward (u : J → ℕ) (Z : Mask I J) : ℝ :=
  if (winset Zᶜ).Nonempty then wt (H u) Z else 0

lemma payment (P Q : Mask I J) (legal : Legal P Q) (u : J → ℕ) :
    respond u P Q = ∑ Z, if Hit P Q Z then reward u Z else 0 := by
  unfold respond
  split
  next h =>
    obtain ⟨r,hr⟩ := h
    unfold test box
    refine sum_congr rfl fun Z _ => ?_
    by_cases h : Hit P Q Z
    · have win : (winset Zᶜ).Nonempty :=
        ⟨r,mem_filter.mpr ⟨mem_univ _,fun j => h.1 (hr j)⟩⟩
      rw [if_pos h,reward,if_pos win]
      exact if_pos (show P ⊆ Zᶜ ∧ Disjoint Q Zᶜ from h)
    · rw [if_neg h]
      exact if_neg (show ¬(P ⊆ Zᶜ ∧ Disjoint Q Zᶜ) from h)
  next no =>
    symm
    apply sum_eq_zero
    intro Z _
    by_cases h : Hit P Q Z
    · rw [if_pos h, reward]
      split
      next yes =>
        obtain ⟨i,hi⟩ := yes
        have root := (mem_filter.mp hi).2
        rcases legal.resolve_left no with ⟨j,hj⟩ | ⟨p,q,c,d,hp,hq,he,hf⟩
        · exact False.elim (disjoint_left.mp h.2 (hj i) (root j))
        · have sub : Q ⊆ Z := by
            intro x hx
            apply Classical.byContradiction
            intro nonmem
            exact disjoint_left.mp h.2 hx (mem_compl.mpr nonmem)
          exact zeroAtom root ⟨p,q,c,d,h.1 hp,h.1 hq,sub he,sub hf⟩ u
      next => rfl
    · exact if_neg h

variable {T : Type} [Fintype T] (P Q : T → Mask I J) (w : T → ℝ)

/-- One fixed proof, evaluated at every set Z of zero cells. -/
def Exact := ∀ Z, (∑ t, if Hit (P t) (Q t) Z then w t else 0) = 1

theorem signedSum [Nonempty I] [Nonempty J] (total : (∑ j, u j) + 2 = Fintype.card I)
    (legal : ∀ t, Legal (P t) (Q t)) (eqn : Exact P Q w) :
    ∑ t, w t * respond u (P t) (Q t) = -(-1:ℝ)^(Fintype.card I) := by
  calc
    _ = ∑ t, ∑ Z, (if Hit (P t) (Q t) Z then w t else 0) * reward u Z := by
      refine sum_congr rfl fun t _ => ?_
      rw [payment _ _ (legal t), mul_sum]
      refine sum_congr rfl fun Z _ => ?_
      split <;> simp
    _ = ∑ Z, ∑ t, (if Hit (P t) (Q t) Z then w t else 0) * reward u Z := sum_comm
    _ = ∑ Z, reward u Z := by
      refine sum_congr rfl fun Z _ => ?_
      rw [← sum_mul, eqn Z, one_mul]
    _ = _ := normalize total

section Profiles

variable {h : ℕ}

def mult (U : Sym J h) (j : J) := Multiset.count j (U : Multiset J)

omit [DecidableEq I] [Fintype I] in
lemma totalMult (U : Sym J h) : ∑ j, mult U j = h := by
  let M := (U : Multiset J)
  have eq : (∑ j ∈ M.toFinset, M.count j) = (∑ j, M.count j) := by
    apply sum_subset (subset_univ _)
    intro j _ miss
    exact Multiset.count_eq_zero.mpr (fun p => miss (Multiset.mem_toFinset.mpr p))
  exact eq.symm.trans (M.toFinset_sum_count_eq.trans Sym.card_coe)

def width (A : Mask I J) (j : J) := (A.filter (fun e => e.2 = j)).card

omit [Fintype I] [DecidableEq I] in
lemma widthSum (A : Mask I J) : ∑ j, width A j = A.card := by
  unfold width
  exact (card_eq_sum_card_fiberwise (s := A) (t := univ) (f := Prod.snd)
    (fun _ _ => mem_univ _)).symm

omit [Fintype I] [Fintype J] in
lemma columnMin (ok : Good u A) (j : J) : u j + 2 ≤ width A j := by
  have hj := ok {j} (singleton_nonempty j)
  simp only [sum_singleton, nbr, mem_singleton] at hj
  exact hj.trans card_image_le

omit [Fintype I] in
lemma required (U : Sym J h) (ok : Good (mult U) A) :
    h + 2 * Fintype.card J ≤ A.card := by
  have e := sum_le_sum (s := univ) (fun j _ => columnMin ok j)
  rw [widthSum, sum_add_distrib,totalMult,sum_const,card_univ,smul_eq_mul,mul_comm] at e
  exact e

omit [Fintype I] in
lemma tight (U : Sym J h) (ok : Good (mult U) A)
    (cap : A.card ≤ h + 2 * Fintype.card J) (j : J) :
    width A j = mult U j + 2 := by
  have eq : (∑ j, (mult U j + 2)) = ∑ j, width A j := by
    rw [widthSum,sum_add_distrib,totalMult,sum_const,card_univ,smul_eq_mul,mul_comm]
    exact le_antisymm (required U ok) cap
  exact ((sum_eq_sum_iff_of_le (s := univ) (fun j _ => columnMin ok j)).mp eq j
    (mem_univ _)).symm

/-- Every nonzero response at the cap uses all optional literals. -/
theorem atCap (U : Sym J h) {L R : Mask I J} (dis : Disjoint L R)
    (cap : (L ∪ R).card ≤ h + 2 * Fintype.card J)
    (yes : respond (mult U) L R ≠ 0) :
    (∃ i, Full L i) ∧ (L ∪ R).card = h + 2 * Fintype.card J ∧
    (∀ j, width (L ∪ R) j = mult U j + 2) ∧
    respond (mult U) L R = (-1:ℝ)^R.card := by
  have someRow : ∃ i, Full L i := by
    by_contra no
    exact yes (if_neg no)
  have eq : respond (mult U) L R = (-1:ℝ)^R.card * H (mult U) (L ∪ R) := by
    rw [respond, if_pos someRow, mixed, sum_eq_single_of_mem R (mem_powerset.mpr Subset.rfl)]
    intro B hb ne
    have sub := mem_powerset.mp hb
    have lt := card_lt_card (Finset.ssubset_iff_subset_ne.mpr ⟨sub,ne⟩)
    have no : ¬ Good (mult U) (L ∪ B) := by
      intro good
      have le := required U good
      rw [card_union_of_disjoint (disjoint_of_subset_right sub dis)] at le
      rw [card_union_of_disjoint dis] at cap
      omega
    simp [H,no]
  have ok : Good (mult U) (L ∪ R) := by
    apply Classical.byContradiction
    intro fail
    exact yes (by simp [eq,H,fail])
  exact ⟨someRow, le_antisymm cap (required U ok), tight U ok cap, by simp [eq,H,ok]⟩

def Profile (U : Sym J h) (A : Mask I J) :=
  A.card = h + 2 * Fintype.card J ∧ ∀ j, width A j = mult U j + 2

omit [Fintype I] [DecidableEq I] in
lemma profileExt {U V : Sym J h} (x : Profile U A) (y : Profile V A) : U = V := by
  apply Sym.ext
  apply Multiset.ext.mpr
  intro j
  exact Nat.add_right_cancel ((x.2 j).symm.trans (y.2 j))

noncomputable def select (U : Sym J h) (A : Mask I J) : ℝ :=
  if Profile U A then 1 else 0

theorem topSum [Nonempty J] (U : Sym J h) (dis : ∀ t, Disjoint (P t) (Q t))
    (cap : ∀ t, (P t ∪ Q t).card ≤ h + 2 * Fintype.card J) (eqn : Exact P Q w) :
    ∑ t, (if Profile U (P t ∪ Q t) then w t * (-1:ℝ)^(Q t).card else 0) = 0 := by
  let F := select (I := I) U
  let v := wt F
  have localEq (t : T) :
      box v (fun Z => Zᶜ) (P t) (Q t) = (-1:ℝ)^(Q t).card * F (P t ∪ Q t) := by
    unfold v
    rw [expand, sum_eq_single_of_mem (Q t) (mem_powerset.mpr Subset.rfl), moment]
    intro B hb ne
    have sub := mem_powerset.mp hb
    have lt := card_lt_card (Finset.ssubset_iff_subset_ne.mpr ⟨sub,ne⟩)
    have no : ¬ Profile U (P t ∪ B) := by
      intro good
      have le := good.1
      have bound := cap t
      rw [card_union_of_disjoint (disjoint_of_subset_right sub (dis t))] at le
      rw [card_union_of_disjoint (dis t)] at bound
      omega
    rw [moment]
    simp [F,select,no]
  have zero : (∑ Z, v Z) = 0 := by
    have no : ¬ Profile U (∅ : Mask I J) := by
      intro good
      have pos := Fintype.card_pos (α := J)
      have eq := good.1
      rw [card_empty] at eq
      omega
    have hm := moment F ∅
    simp only [box, empty_subset, disjoint_empty_left, and_self, if_true] at hm
    exact hm.trans (if_neg no)
  calc
    _ = ∑ t, ∑ Z, (if Hit (P t) (Q t) Z then w t else 0) * v Z := by
      refine sum_congr rfl fun t _ => ?_
      have pay : (∑ Z, (if Hit (P t) (Q t) Z then w t else 0) * v Z) =
          w t * box v (fun Z => Zᶜ) (P t) (Q t) := by
        rw [box,mul_sum]
        refine sum_congr rfl fun Z _ => ?_
        simp [Hit,ite_mul,mul_ite]
      rw [pay,localEq]
      simp [F,select,mul_ite]
    _ = ∑ Z, ∑ t, (if Hit (P t) (Q t) Z then w t else 0) * v Z := sum_comm
    _ = 0 := by simp_rw [← sum_mul,eqn _,one_mul]; exact zero

noncomputable def selected (U : Sym J h) (b : Bool) : Finset T :=
  univ.filter fun t => w t ≠ 0 ∧ Profile U (P t ∪ Q t) ∧
    decide (respond (mult U) (P t) (Q t) ≠ 0) = b

theorem halves [Nonempty I] [Nonempty J] (U : Sym J h)
    (rowsCount : h+2 = Fintype.card I) (dis : ∀ t, Disjoint (P t) (Q t))
    (cap : ∀ t, (P t ∪ Q t).card ≤ h + 2 * Fintype.card J)
    (legal : ∀ t, Legal (P t) (Q t)) (eqn : Exact P Q w) (b : Bool) :
    1 ≤ ∑ t ∈ selected P Q w U b, |w t| := by
  let g := fun t => w t * (-1:ℝ)^(Q t).card
  have pos : ∑ t ∈ selected P Q w U true, g t = -(-1:ℝ)^(Fintype.card I) := by
    rw [selected, sum_filter, ← signedSum P Q w ((totalMult U).symm ▸ rowsCount :
      (∑ j, mult U j) + 2 = Fintype.card I) legal eqn]
    refine sum_congr rfl fun t _ => ?_
    by_cases z : w t = 0
    · simp [g,z]
    by_cases yes : respond (mult U) (P t) (Q t) ≠ 0
    · obtain ⟨_,a,x,sign⟩ := atCap U (dis t) (cap t) yes
      have pr : Profile U (P t ∪ Q t) := ⟨a,x⟩
      rw [if_pos ⟨z,pr,decide_eq_true yes⟩, sign]
    · simp [not_ne_iff.mp yes]
  have add : (∑ t ∈ selected P Q w U true, g t) +
      (∑ t ∈ selected P Q w U false, g t) = 0 := by
    rw [selected,selected,sum_filter,sum_filter, ← sum_add_distrib]
    refine Eq.trans ?_ (topSum P Q w U dis cap eqn)
    refine sum_congr rfl fun t _ => ?_
    by_cases z : w t = 0
    · simp [z,g]
    by_cases h1 : Profile U (P t ∪ Q t) <;>
      cases h2 : decide (respond (mult U) (P t) (Q t) ≠ 0) <;> simp [g,h1,z]
  have norm : |∑ t ∈ selected P Q w U b, g t| = 1 := by
    cases b
    · rw [eq_neg_of_add_eq_zero_right add, pos]
      simp
    · simp [pos]
  have le := abs_sum_le_sum_abs g (selected P Q w U b)
  rw [norm] at le
  simpa [g,abs_mul,abs_pow] using le

section Count

omit [Fintype T] in
lemma aggregate {K : Type} [Fintype K] (f : K → Finset T) (G : Finset T)
    (incl : ∀ k, f k ⊆ G)
    (unique : ∀ k l t, t ∈ f k → t ∈ f l → k = l)
    (each : ∀ k, 1 ≤ ∑ t ∈ f k, |w t|) :
    Fintype.card K ≤ G.card ∧ (Fintype.card K : ℝ) ≤ ∑ t ∈ G, |w t| := by
  have dis : (univ : Finset K).toSet.PairwiseDisjoint f := by
    intro k _ l _ ne
    exact disjoint_left.mpr (fun t ht ht' => ne (unique k l t ht ht'))
  have sub : univ.biUnion f ⊆ G := by
    intro t ht
    obtain ⟨k,_,h⟩ := mem_biUnion.mp ht
    exact incl k h
  constructor
  · refine le_trans ?_ (card_le_card sub)
    rw [card_biUnion dis]
    have le := sum_le_sum (s := univ) (f := fun _ : K => 1)
      (g := fun k => (f k).card) (by
        intro k _
        have ne : f k ≠ ∅ := by
          intro e
          have hk := each k
          rw [e,sum_empty] at hk
          exact (not_le_of_gt zero_lt_one) hk
        exact card_pos.mpr (nonempty_iff_ne_empty.mpr ne))
    simpa using le
  · refine le_trans ?_ (sum_le_sum_of_subset_of_nonneg sub (fun t _ _ => abs_nonneg (w t)))
    rw [sum_biUnion dis]
    simpa using (sum_le_sum (s := univ) (fun k _ => each k))

noncomputable def top (h : ℕ) : Finset T :=
  univ.filter fun t => w t ≠ 0 ∧ (P t ∪ Q t).card = h + 2 * Fintype.card J

noncomputable def rowTop (h : ℕ) : Finset T :=
  (top P Q w h).filter fun t => ∃ i, Full (P t) i

lemma selectedInfo (U : Sym J h) (b : Bool) (t : T) (ht : t ∈ selected P Q w U b) :
    t ∈ top P Q w h ∧ Profile U (P t ∪ Q t) ∧
    decide (respond (mult U) (P t) (Q t) ≠ 0) = b := by
  obtain ⟨_,ne,pr,d⟩ := mem_filter.mp ht
  exact ⟨mem_filter.mpr ⟨mem_univ _,ne,pr.1⟩,pr,d⟩

variable [Nonempty I] [Nonempty J]

/-- Support and absolute coefficient sum just on top-degree row terms. -/
theorem rowLower (rowsCount : h+2 = Fintype.card I) (dis : ∀ t, Disjoint (P t) (Q t))
    (cap : ∀ t, (P t ∪ Q t).card ≤ h + 2 * Fintype.card J)
    (legal : ∀ t, Legal (P t) (Q t)) (eqn : Exact P Q w) :
    (Fintype.card J + h - 1).choose h ≤ (rowTop P Q w h).card ∧
    ((Fintype.card J + h - 1).choose h : ℝ) ≤ ∑ t ∈ rowTop P Q w h, |w t| := by
  rw [← Sym.card_sym_eq_choose (α := J)]
  apply aggregate w (fun U : Sym J h => selected P Q w U true)
  · intro U t ht
    obtain ⟨mem,_,yes⟩ := selectedInfo P Q w U true t ht
    exact mem_filter.mpr ⟨mem, (atCap U (dis t) (cap t) (of_decide_eq_true yes)).1⟩
  · intro U V t hu hv
    exact profileExt (selectedInfo P Q w _ _ _ hu).2.1 (selectedInfo P Q w _ _ _ hv).2.1
  · exact fun U => halves P Q w U rowsCount dis cap legal eqn true

/-- Support and mass counting both groups per profile, including
    the compensating terms needed for the full-cube identity. -/
theorem topLower (rowsCount : h+2 = Fintype.card I) (dis : ∀ t, Disjoint (P t) (Q t))
    (cap : ∀ t, (P t ∪ Q t).card ≤ h + 2 * Fintype.card J)
    (legal : ∀ t, Legal (P t) (Q t)) (eqn : Exact P Q w) :
    2 * (Fintype.card J + h - 1).choose h ≤ (top P Q w h).card ∧
    2 * ((Fintype.card J + h - 1).choose h : ℝ) ≤ ∑ t ∈ top P Q w h, |w t| := by
  let f := fun k : Bool × Sym J h => selected P Q w k.2 k.1
  have inc : ∀ k, f k ⊆ top P Q w h := fun k t ht => (selectedInfo P Q w k.2 k.1 t ht).1
  have uniq : ∀ k l t, t ∈ f k → t ∈ f l → k = l := by
    rintro ⟨b,U⟩ ⟨c,V⟩ t hu hv
    obtain ⟨_,pu,du⟩ := selectedInfo P Q w U b t hu
    obtain ⟨_,pv,dv⟩ := selectedInfo P Q w V c t hv
    have e := profileExt pu pv
    subst V
    exact Prod.ext (du.symm.trans dv) rfl
  have both := aggregate w f (top P Q w h) inc uniq
    (fun k => halves P Q w k.2 rowsCount dis cap legal eqn k.1)
  simpa [Fintype.card_prod,Sym.card_sym_eq_choose] using both

end Count
end Profiles

#print axioms cancel
#print axioms mixed
#print axioms zeroAtom
#print axioms normalize
#print axioms signedSum
#print axioms atCap
#print axioms topSum
#print axioms halves
#print axioms rowLower
#print axioms topLower

end Columns
