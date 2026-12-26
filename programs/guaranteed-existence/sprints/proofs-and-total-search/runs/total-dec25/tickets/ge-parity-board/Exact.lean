import Mathlib.Analysis.MeanInequalities
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Nat.Factorial.Basic
import Mathlib.Tactic.Linarith

open Finset
open scoped Classical
noncomputable section
namespace BoardReplication

/-! A functional on the full board, for the empty-row product and
    arbitrary extra cells of both signs. Columns are the holes. -/

section Boolean
variable {E : Type*} [DecidableEq E]

def monomial (P A : Finset E) : ℝ := if P ⊆ A then 1 else 0

theorem alternating (Z A : Finset E) :
    (∑ T ∈ Z.powerset, (-1 : ℝ)^T.card * monomial T A) =
      if Disjoint Z A then 1 else 0 := by
  let g := fun x => if x ∈ A then (-1 : ℝ) else 0
  calc
    _ = ∏ x ∈ Z, (1 + g x) := by
      rw [prod_one_add]
      refine sum_congr rfl fun T _ => ?_
      by_cases h : T ⊆ A
      · have hh : (∏ x ∈ T, g x) = ∏ _x ∈ T, (-1 : ℝ) :=
          prod_congr rfl fun x hx => if_pos (h hx)
        simp [monomial, h, hh]
      · obtain ⟨x, hx, hn⟩ := not_subset.mp h
        have hz : g x = 0 := if_neg hn
        rw [prod_eq_zero hx hz]
        simp [monomial, h]
    _ = _ := by
      split
      · rename_i h
        exact prod_eq_one fun x hx => by simp [g, disjoint_left.mp h hx]
      · rename_i h
        obtain ⟨x,hx,ha⟩ := not_disjoint_iff.mp h
        exact prod_eq_zero hx (by simp [g, ha])

def diff (S : Finset E) (f : Finset E → ℝ) : ℝ :=
  ∑ T ∈ S.powerset, (-1 : ℝ)^T.card * f (S \ T)

theorem coefficient (P S : Finset E) :
    diff S (monomial P) = if S = P then 1 else 0 := by
  by_cases hp : P ⊆ S
  · have eq : diff S (monomial P) = if Disjoint S (S \ P) then 1 else 0 := by
      rw [← alternating]
      refine sum_congr rfl fun T ht => ?_
      have hts := mem_powerset.mp ht
      have h : P ⊆ S \ T ↔ T ⊆ S \ P := by
        constructor
        · intro h x hx
          exact mem_sdiff.mpr ⟨hts hx, fun hx' => (mem_sdiff.mp (h hx')).2 hx⟩
        · intro h x hx
          exact mem_sdiff.mpr ⟨hp hx, fun hx' => (mem_sdiff.mp (h hx')).2 hx⟩
      simp only [monomial, h]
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
    simp [monomial, h]

end Boolean

variable {R C : Type*} [Fintype R] [Fintype C] [DecidableEq R] [DecidableEq C]

def matching (S : Finset (R × C)) : Prop :=
  Set.InjOn Prod.fst (↑S : Set (R × C)) ∧ Set.InjOn Prod.snd (↑S : Set (R × C))

def moment (S : Finset (R × C)) : ℝ :=
  if matching S then ((Fintype.card C - S.card).factorial : ℝ) else 0

def test (f : Finset (R × C) → ℝ) : ℝ := ∑ S, moment S * diff S f

theorem on_monomial (P : Finset (R × C)) : test (monomial P) = moment P := by
  simp only [test, coefficient, mul_ite, mul_one, mul_zero, sum_ite_eq', mem_univ, if_true]

theorem supported {f g : Finset (R × C) → ℝ}
    (h : ∀ S, matching S → f S = g S) : test f = test g := by
  refine sum_congr rfl fun S _ => ?_
  by_cases hh : matching S
  · congr 1
    refine sum_congr rfl fun T _ => ?_
    have sub : (↑(S \ T) : Set (R × C)) ⊆ S := fun _ hx => (mem_sdiff.mp hx).1
    rw [h _ ⟨hh.1.mono sub, hh.2.mono sub⟩]
  · simp [moment, hh]

theorem test_sum {I : Type*} (s : Finset I) (c : I → ℝ) (f : I → Finset (R × C) → ℝ) :
    test (fun X => ∑ i ∈ s, c i * f i X) = ∑ i ∈ s, c i * test (f i) := by
  unfold test diff
  simp only [mul_sum]
  rw [sum_comm (s := s)]
  refine sum_congr rfl fun S _ => ?_
  rw [sum_comm (s := s)]
  refine sum_congr rfl fun T _ => sum_congr rfl fun i _ => ?_
  ring

theorem test_sub (f g : Finset (R × C) → ℝ) :
    test (fun X => f X - g X) = test f - test g := by
  simp only [test, diff, mul_sub, sum_sub_distrib]

def free (i : R) (S : Finset (R × C)) : Prop := ∀ j : C, (i,j) ∉ S

def rowMon (i : R) (P X : Finset (R × C)) : ℝ :=
  if free i X then monomial P X else 0

omit [Fintype R] in
lemma linearize (i : R) (P X : Finset (R × C)) (hX : matching X) :
    rowMon i P X = monomial P X - ∑ j : C, monomial (insert (i,j) P) X := by
  by_cases hp : P ⊆ X
  · by_cases hf : free i X
    · have hz : ∀ j : C, monomial (insert (i,j) P) X = 0 := by
        intro j
        simp [monomial, insert_subset_iff, hf j]
      simp [rowMon, hf, hz]
    · obtain ⟨j,hj⟩ := not_forall.mp hf
      have hx := not_not.mp hj
      rw [sum_eq_single j]
      · simp [rowMon, hf, monomial, insert_subset_iff, hp, hx]
      · intro k _ hne
        have hn : (i,k) ∉ X := fun he =>
          hne (congrArg Prod.snd (hX.1 he hx (by rfl)))
        simp [monomial, insert_subset_iff, hn]
      · simp
  · simp [rowMon, monomial, hp, insert_subset_iff]

omit [Fintype R] [Fintype C] in
lemma add_cell {i : R} {P : Finset (R × C)} (hp : matching P) (hf : free i P)
    (j : C) : matching (insert (i,j) P) ↔ j ∉ P.image Prod.snd := by
  have no : i ∉ Prod.fst '' (↑P : Set (R × C)) := by
    rintro ⟨⟨a,b⟩, hx, h⟩
    change a = i at h
    subst a
    exact hf b hx
  have he : (i,j) ∉ (↑P : Set (R × C)) := hf j
  unfold matching
  rw [coe_insert, Set.injOn_insert he, Set.injOn_insert he]
  simp only [hp.1, hp.2, no, not_false_eq_true, true_and, mem_image, Set.mem_image, mem_coe]

def full (i : R) (P : Finset (R × C)) : Prop :=
  matching P ∧ free i P ∧ P.card = Fintype.card C

theorem row_value (i : R) (P : Finset (R × C)) :
    test (rowMon i P) = if full i P then 1 else 0 := by
  by_cases he : matching P ∧ free i P
  · obtain ⟨hp,hf⟩ := he
    have hcard : (P.image Prod.snd).card = P.card := card_image_iff.mpr hp.2
    have hcount := (P.image Prod.snd).card_le_univ
    rw [hcard] at hcount
    have hsum : (∑ j : C, moment (insert (i,j) P)) =
        ((Fintype.card C - P.card : ℕ) : ℝ) *
        ((Fintype.card C - (P.card+1)).factorial : ℝ) := by
      calc
        _ = ∑ j : C, if j ∈ (P.image Prod.snd)ᶜ then
            ((Fintype.card C - (P.card+1)).factorial : ℝ) else 0 := by
          refine sum_congr rfl fun j _ => ?_
          simp only [moment, add_cell hp hf, card_insert_of_not_mem (hf j), mem_compl]
        _ = _ := by rw [sum_ite_mem]; simp [card_compl, hcard]
    have split : test (rowMon i P) = moment P - ∑ j : C, moment (insert (i,j) P) := by
      have h := test_sum univ (fun _ : C => (1:ℝ))
          (fun j => monomial (insert (i,j) P))
      simp only [one_mul, on_monomial] at h
      rw [← h, ← on_monomial P, ← test_sub]
      exact supported (linearize i P)
    rw [split, hsum]
    simp only [moment, hp, full, hf, true_and, if_true]
    by_cases heq : P.card = Fintype.card C
    · simp [heq]
    · have h : Fintype.card C - P.card = (Fintype.card C - (P.card+1)) + 1 := by omega
      rw [if_neg heq, h, Nat.factorial_succ, Nat.cast_mul, sub_self]
  · have hn : ¬full i P := fun h => he ⟨h.1,h.2.1⟩
    rw [if_neg hn]
    have hh : test (rowMon i P) = test (fun _ : Finset (R × C) => 0) := by
      refine supported fun X hx => ?_
      by_cases h : free i X
      · have hsub : ¬P ⊆ X := by
          intro hs
          have hs' : (↑P : Set (R × C)) ⊆ X := hs
          exact he ⟨⟨hx.1.mono hs',hx.2.mono hs'⟩, fun j hj => h j (hs hj)⟩
        simp [rowMon, h, monomial, hsub]
      · simp [rowMon, h]
    rw [hh]
    simp [test, diff]

/-- P and Z contain the additional positive and forbidden cells.
    The factors on the named empty row occur in rowMon. -/
def mask (i : R) (P Z X : Finset (R × C)) : ℝ :=
  rowMon i P X * (if Disjoint Z X then 1 else 0)

def choices (i : R) (P Z : Finset (R × C)) : Finset (Finset (R × C)) :=
  Z.powerset.filter (fun T => full i (P ∪ T))

omit [Fintype R] [Fintype C] in
theorem expand (i : R) (P Z X : Finset (R × C)) :
    mask i P Z X = ∑ T ∈ Z.powerset, (-1 : ℝ)^T.card * rowMon i (P ∪ T) X := by
  rw [mask, ← alternating, mul_sum]
  refine sum_congr rfl fun T _ => ?_
  by_cases h : free i X <;> by_cases hp : P ⊆ X <;> by_cases ht : T ⊆ X <;>
    simp [rowMon, monomial, union_subset_iff, h, hp, ht]

/-- The exact common sign retains the saturated matchings for subsequent
    permanent estimates. The empty family contributes zero. -/
theorem signed (i : R) (P Z : Finset (R × C)) (hd : Disjoint P Z) :
    test (mask i P Z) =
      (-1 : ℝ) ^ (Fintype.card C - P.card) * (choices i P Z).card := by
  calc
    _ = ∑ T ∈ Z.powerset, (-1 : ℝ)^T.card * test (rowMon i (P ∪ T)) := by
      rw [← test_sum Z.powerset (fun T => (-1:ℝ)^T.card)
        (fun T => rowMon i (P ∪ T))]
      exact supported fun X _ => expand i P Z X
    _ = ∑ T ∈ choices i P Z, (-1 : ℝ)^T.card := by
      simp only [choices, sum_filter, row_value, mul_ite, mul_one, mul_zero]
    _ = ∑ _T ∈ choices i P Z, (-1 : ℝ) ^ (Fintype.card C - P.card) := by
      refine sum_congr rfl fun T ht => ?_
      obtain ⟨hz, ht'⟩ := mem_filter.mp ht
      have he := ht'.2.2
      rw [card_union_of_disjoint (Disjoint.mono_right (mem_powerset.mp hz) hd)] at he
      rw [show Fintype.card C - P.card = T.card by omega]
    _ = _ := by simp [mul_comm]

def fiber (A : Finset (R × C)) (j : C) := A.filter fun x => x.2 = j

omit [Fintype R] in
theorem count_le (i : R) (P Z : Finset (R × C)) (hd : Disjoint P Z) :
    (choices i P Z).card ≤ ∏ j : C, (fiber (P ∪ Z) j).card := by
  have covered : ∀ T : ↥(choices i P Z), ∀ j : C,
      ∃ x ∈ P ∪ T.val, x.2 = j := by
    intro T j
    have h : full i (P ∪ T.val) := (mem_filter.mp T.property).2
    have all : (P ∪ T.val).image Prod.snd = univ :=
      (card_eq_iff_eq_univ _).mp ((card_image_iff.mpr h.1.2).trans h.2.2)
    apply mem_image.mp
    rw [all]
    exact mem_univ j
  choose x hx hj using covered
  have inside (T : ↥(choices i P Z)) : T.val ⊆ Z :=
    mem_powerset.mp (mem_filter.mp T.property).1
  let code (T : ↥(choices i P Z)) (j : C) : ↥(fiber (P ∪ Z) j) :=
    ⟨x T j, mem_filter.mpr ⟨(union_subset_union Subset.rfl (inside T)) (hx T j), hj T j⟩⟩
  have recover (T U : ↥(choices i P Z)) (h : code T = code U) : T.val ⊆ U.val := by
    intro y hy
    have matchT : full i (P ∪ T.val) := (mem_filter.mp T.property).2
    have hy' : y ∈ P ∪ T.val := mem_union_right _ hy
    have hxy : x T y.2 = y := matchT.1.2 (hx T y.2) hy' (hj T y.2)
    have eq : x T y.2 = x U y.2 := congrArg Subtype.val (congrFun h y.2)
    have hyU : y ∈ P ∪ U.val := (eq.symm.trans hxy) ▸ hx U y.2
    exact (mem_union.mp hyU).resolve_left fun hp => disjoint_left.mp hd hp (inside T hy)
  have main := Fintype.card_le_of_injective code (by
    intro T U h
    exact Subtype.ext (Subset.antisymm (recover T U h) (recover U T h.symm)))
  simpa only [Fintype.card_pi, Fintype.card_coe] using main

omit [Fintype R] [DecidableEq R] in
theorem arithmetic (A : Finset (R × C)) (hn : 0 < Fintype.card C) :
    (∏ j : C, ((fiber A j).card : ℝ)) ≤
      ((A.card : ℝ) / Fintype.card C) ^ Fintype.card C := by
  have hsum : (∑ j : C, (fiber A j).card) = A.card := by
    simpa [fiber] using
      sum_card_fiberwise_eq_card_filter A (univ : Finset C) Prod.snd
  have h := Real.geom_mean_le_arith_mean (univ : Finset C) (fun _ => 1)
    (fun j => ((fiber A j).card : ℝ)) (fun _ _ => by norm_num)
    (by simpa using hn) (fun _ _ => by positivity)
  simp only [Real.rpow_one, one_mul, sum_const, card_univ, nsmul_eq_mul, mul_one,
    ← Nat.cast_sum, hsum] at h
  have hpow := pow_le_pow_left₀ (Real.rpow_nonneg (by positivity) _) h (Fintype.card C)
  rwa [Real.rpow_inv_natCast_pow (by positivity) hn.ne'] at hpow

/-- A zero charge is available to every function that vanishes on all
    matching boards. This includes any refinement of either collision.
    An empty-row label pays for exactly the distinct off-row cells. -/
def priced (W : Finset (R × C) → ℝ) (q : ℝ) : Prop :=
  ((∀ X, matching X → W X = 0) ∧ q = 0) ∨
  ∃ (i : R) (P Z : Finset (R × C)), Disjoint P Z ∧ free i P ∧ free i Z ∧
    W = mask i P Z ∧ q = (((P ∪ Z).card : ℝ) / Fintype.card C) ^ Fintype.card C

theorem price (hn : 0 < Fintype.card C) {W : Finset (R × C) → ℝ} {q : ℝ}
    (h : priced W q) : |test W| ≤ q := by
  rcases h with ⟨hz,rfl⟩ | ⟨i,P,Z,hd,_,_,rfl,rfl⟩
  · have h0 : test W = test (fun _ : Finset (R × C) => 0) := supported hz
    rw [h0]
    simp [test, diff]
  · rw [signed i P Z hd, abs_mul, abs_pow, abs_neg, abs_one, one_pow, one_mul,
        abs_of_nonneg (Nat.cast_nonneg _)]
    apply le_trans _ (arithmetic (P ∪ Z) hn)
    exact_mod_cast count_le i P Z hd

/-- The weighted bound holds even for an identity only on partial matchings.
    Supply one price per chosen label. The index set can be any finite list. -/
theorem weighted {I : Type*} (s : Finset I) (c q : I → ℝ)
    (W : I → Finset (R × C) → ℝ) (hn : 0 < Fintype.card C)
    (legal : ∀ j ∈ s, priced (W j) (q j))
    (identity : ∀ X, matching X → ∑ j ∈ s, c j * W j X = 1) :
    ((Fintype.card C).factorial : ℝ) ≤ ∑ j ∈ s, |c j| * q j := by
  have same : test (fun X => ∑ j ∈ s, c j * W j X) = test (monomial ∅) :=
    supported fun X hx => by rw [identity X hx]; simp [monomial]
  rw [test_sum, on_monomial] at same
  have m0 : moment (∅ : Finset (R × C)) = (Fintype.card C).factorial := by
    simp [moment, matching]
  rw [m0] at same
  calc
    _ = |∑ j ∈ s, c j * test (W j)| := by rw [same, abs_of_nonneg (Nat.cast_nonneg _)]
    _ ≤ ∑ j ∈ s, |c j * test (W j)| := abs_sum_le_sum_abs _ _
    _ ≤ _ := by
      refine sum_le_sum fun j hj => ?_
      rw [abs_mul]
      exact mul_le_mul_of_nonneg_left (price hn (legal j hj)) (abs_nonneg _)

#print axioms coefficient
#print axioms row_value
#print axioms signed
#print axioms count_le
#print axioms weighted

/-- An input mask includes all fixed cells, even those in the source. -/
def value (P Z X : Finset (R × C)) : ℝ :=
  monomial P X * (if Disjoint Z X then 1 else 0)

/-- none labels a row or column collision. some i labels an empty row. -/
def legal (P Z : Finset (R × C)) (tag : Option R) : Prop :=
  Disjoint P Z ∧ match tag with
    | none => ¬matching P
    | some i => ∀ j : C, (i,j) ∈ Z

def fee (P Z : Finset (R × C)) (tag : Option R) : ℝ :=
  match tag with
  | none => 0
  | some _ => ((((P ∪ Z).card - Fintype.card C : ℕ) : ℝ) /
                 Fintype.card C) ^ Fintype.card C

omit [Fintype R] in
theorem input_price (P Z : Finset (R × C)) (tag : Option R)
    (ok : legal P Z tag) : priced (value P Z) (fee P Z tag) := by
  obtain ⟨hd, hw⟩ := ok
  cases tag with
  | none =>
    refine Or.inl ⟨fun X hx => ?_, rfl⟩
    have hn : ¬P ⊆ X := by
      intro hs
      have hs' : (↑P : Set (R × C)) ⊆ X := hs
      exact hw ⟨hx.1.mono hs',hx.2.mono hs'⟩
    simp [value, monomial, hn]
  | some i =>
    change ∀ j : C, (i,j) ∈ Z at hw
    let row := (univ : Finset C).image (Prod.mk i)
    have hr : ∀ j : C, (i,j) ∈ row := fun j => mem_image_of_mem _ (mem_univ j)
    have hsub : row ⊆ Z := by
      intro x hx
      obtain ⟨j,_,rfl⟩ := mem_image.mp hx
      exact hw j
    have cr : row.card = Fintype.card C := by
      have hi : Function.Injective (Prod.mk i : C → R × C) :=
        fun _ _ h => congrArg Prod.snd h
      exact (card_image_of_injective _ hi).trans card_univ
    refine Or.inr ⟨i, P, Z \ row, hd.mono_right sdiff_subset,
      fun j hj => disjoint_left.mp hd hj (hw j),
      fun j hj => (mem_sdiff.mp hj).2 (hr j), ?_, ?_⟩
    · funext X
      have iff : Disjoint Z X ↔ free i X ∧ Disjoint (Z \ row) X := by
        constructor
        · intro dis
          exact ⟨fun j => disjoint_left.mp dis (hw j), dis.mono_left sdiff_subset⟩
        · rintro ⟨hf,dis⟩
          refine disjoint_left.mpr fun x hz hx => ?_
          by_cases ha : x ∈ row
          · obtain ⟨j,_,rfl⟩ := mem_image.mp ha
            exact hf j hx
          exact disjoint_left.mp dis (mem_sdiff.mpr ⟨hz,ha⟩) hx
      by_cases hf : free i X <;> simp [mask, value, rowMon, iff, hf]
    · have hc : (P ∪ (Z \ row)).card = (P ∪ Z).card - Fintype.card C := by
        rw [card_union_of_disjoint (hd.mono_right sdiff_subset),
          card_union_of_disjoint hd, card_sdiff hsub, cr]
        have h := card_le_card hsub
        rw [cr] at h
        omega
      rw [fee, hc]

/-- Direct board version with arbitrary labels, total degree, and no
    symmetry or sign restrictions on the supplied real coefficients. -/
theorem board_bound {I : Type*} (s : Finset I) (c : I → ℝ)
    (P Z : I → Finset (R × C)) (tag : I → Option R)
    (hn : 0 < Fintype.card C) (ok : ∀ j ∈ s, legal (P j) (Z j) (tag j))
    (identity : ∀ X, ∑ j ∈ s, c j * value (P j) (Z j) X = 1) :
    ((Fintype.card C).factorial : ℝ) ≤
      ∑ j ∈ s, |c j| * fee (P j) (Z j) (tag j) :=
  weighted s c _ (fun j => value (P j) (Z j)) hn
    (fun j hj => input_price _ _ _ (ok j hj)) (fun X _ => identity X)

#print axioms board_bound

end BoardReplication
