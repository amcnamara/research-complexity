import Mathlib.Algebra.BigOperators.Group.Finset.Powerset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Finset.Prod
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring

/-!
A second difference inside one row. The powerset pairing and the
constant-row OR calculation adapt ge-check-fifteen/Rows.lean at
4715b6c06a007799cd3e000b13932157c4961b6e.
-/
namespace Lower
open Finset
open scoped Classical
variable {I : Type} {T : Type} [Fintype T]

abbrev Mat (I : Type) := I → I → Prop

structure Mask (I : Type) where
  cells : Finset (I × I)
  pattern : Mat I

def Hit (p : Mask I) (x : Mat I) :=
  ∀ i j, (i,j) ∈ p.cells → (x i j ↔ p.pattern i j)

def Win (p : Mask I) (i : I) :=
  ∀ j, (i,j) ∈ p.cells ∧ p.pattern i j

def Loss (p : Mask I) (j : I) :=
  ∀ i, (i,j) ∈ p.cells ∧ ¬ p.pattern i j

def Alt (p : Mask I) :=
  ∃ i r j k, (i,j) ∈ p.cells ∧ p.pattern i j ∧ (r,k) ∈ p.cells ∧ p.pattern r k ∧
    (i,k) ∈ p.cells ∧ ¬ p.pattern i k ∧ (r,j) ∈ p.cells ∧ ¬ p.pattern r j

def Legal (p : Mask I) :=
  (∃ i, Win p i) ∨ (∃ j, Loss p j) ∨ Alt p

def Row (x : Mat I) := ∃ i, ∀ j, x i j

def flat (S : Finset I) : Mat I := fun i _ => i ∈ S

/-- S switches on rows and U turns off selected cells of row b. -/
def test (b : I) (U S : Finset I) : Mat I :=
  fun i j => i ∈ S ∧ (i ≠ b ∨ j ∉ U)

theorem test_empty (b : I) (S : Finset I) : test b ∅ S = flat S := by
  funext i j
  simp [test, flat]

theorem noAlt {p : Mask I} {b : I} {U S : Finset I}
    (hit : Hit p (test b U S)) : ¬ Alt p := by
  rintro ⟨i,r,j,k,hij,a,hrk,d,hik,f,hrj,g⟩
  have ha := (hit i j hij).mpr a
  have hd := (hit r k hrk).mpr d
  have hf := mt (hit i k hik).mp f
  have hg := mt (hit r j hrj).mp g
  have ib : i = b := by
    by_contra h
    exact hf ⟨ha.1, Or.inl h⟩
  have rb : r = b := by
    by_contra h
    exact hg ⟨hd.1, Or.inl h⟩
  exact hf ((rb.trans ib.symm) ▸ hd)

noncomputable def pay (p : Mask I) (w : ℝ) (x : Mat I) : ℝ :=
  if Hit p x then w else 0

noncomputable def rowPay (p : Mask I) (w : ℝ) (x : Mat I) : ℝ :=
  if ∃ i, Win p i then pay p w x else 0

noncomputable def target (x : Mat I) : ℝ := if Row x then 1 else 0

variable (P : T → Mask I) (W : T → ℝ)
def Exact := ∀ x, ∑ t, pay (P t) (W t) x = 1

theorem rowEquation (legal : ∀ t, Legal (P t)) (he : Exact P W)
    (b : I) (U S : Finset I) :
    ∑ t, rowPay (P t) (W t) (test b U S) = target (test b U S) := by
  unfold target
  split
  next h =>
    rw [← he (test b U S)]
    refine sum_congr rfl fun t _ => ?_
    by_cases win : ∃ i, Win (P t) i
    · simp [rowPay, win]
    have miss : ¬ Hit (P t) (test b U S) := by
      intro hit
      rcases (legal t).resolve_left win with ⟨j,hj⟩ | ha
      · obtain ⟨i, hi⟩ := h
        exact (hj i).2 ((hit i j (hj i).1).mp (hi j))
      · exact noAlt hit ha
    simp [rowPay, pay, win, miss]
  next h =>
    apply sum_eq_zero
    intro t _
    by_cases win : ∃ i, Win (P t) i
    · have miss : ¬ Hit (P t) (test b U S) := by
        intro hit
        obtain ⟨i,hi⟩ := win
        exact h ⟨i, fun j => (hit i j (hi j).1).mpr (hi j).2⟩
      simp [rowPay, pay, win, miss]
    · simp [rowPay, win]

variable [Fintype I]

noncomputable def diff (g : Finset I → ℝ) : ℝ :=
  ∑ S ∈ univ.powerset, (-1:ℝ)^S.card * g S

theorem cancel (g : Finset I → ℝ) (i : I)
    (same : ∀ S, g (insert i S) = g S) : diff g = 0 := by
  unfold diff
  rw [← insert_erase (mem_univ i), sum_powerset_insert (by simp),
    ← sum_add_distrib]
  refine sum_eq_zero fun S hs => ?_
  have hi : i ∉ S := fun hx => (mem_erase.mp (mem_powerset.mp hs hx)).1 rfl
  rw [card_insert_of_not_mem hi, same, pow_succ]
  ring

theorem isolate (g : Finset I → ℝ) (h : ∀ s, s ≠ ∅ → g s = 0) :
    diff g = g ∅ := by
  unfold diff
  rw [sum_eq_single_of_mem ∅ (by simp)]
  · simp
  · intro s _ hs
    rw [h s hs, mul_zero]

theorem sumDiff (g : T → Finset I → ℝ) :
    diff (fun S => ∑ t, g t S) = ∑ t, diff (g t) := by
  simp only [diff, mul_sum]
  exact sum_comm

noncomputable def base (f : Mat I → ℝ) := diff fun S => f (flat S)
noncomputable def inner (b : I) (f : Mat I → ℝ) (U : Finset I) :=
  diff fun S => f (test b U S)
noncomputable def mixed (b : I) (f : Mat I → ℝ) := diff (inner b f)

theorem normBase (b : I) : base (I := I) target = -1 := by
  have eq (S : Finset I) : target (flat S) = 1 - (if S = ∅ then 1 else 0) := by
    have hit : Row (flat S) ↔ S ≠ ∅ := by
      constructor
      · rintro ⟨i,hi⟩
        exact nonempty_iff_ne_empty.mp ⟨i,hi b⟩
      · intro h
        obtain ⟨i,hi⟩ := nonempty_iff_ne_empty.mpr h
        exact ⟨i,fun _ => hi⟩
    simp only [target, hit]
    by_cases e : S = ∅ <;> simp [e]
  have one : diff (fun _ : Finset I => (1:ℝ)) = 0 := cancel _ b (fun _ => rfl)
  have spike : diff (fun S : Finset I => if S = ∅ then (1:ℝ) else 0) = 1 :=
    by simpa using isolate (I := I) (fun S => if S = ∅ then (1:ℝ) else 0) (fun _ h => if_neg h)
  unfold base
  simp_rw [eq]
  unfold diff at *
  simp_rw [mul_sub, sum_sub_distrib]
  rw [one, spike, zero_sub]

theorem normMixed (b : I) : mixed b target = -1 := by
  have vanish (U : Finset I) (h : U ≠ ∅) : inner b target U = 0 := by
    apply cancel _ b
    intro S
    have same : Row (test b U (insert b S)) ↔ Row (test b U S) := by
      obtain ⟨j,hj⟩ := nonempty_iff_ne_empty.mpr h
      constructor
      · rintro ⟨i,hi⟩
        have ne : i ≠ b := (hi j).2.resolve_right (fun q => q hj)
        exact ⟨i,fun k => ⟨(mem_insert.mp (hi k).1).resolve_left ne, Or.inl ne⟩⟩
      · rintro ⟨i,hi⟩
        exact ⟨i,fun k => ⟨mem_insert_of_mem (hi k).1, (hi k).2⟩⟩
    simp only [target, same]
  rw [mixed, isolate _ vanish]
  simpa only [inner, test_empty, base] using normBase b

omit [Fintype I] in
theorem rowLocal {p : Mask I} {x y : Mat I} (w : ℝ)
    (same : ∀ i j, (i,j) ∈ p.cells → (x i j ↔ y i j)) : rowPay p w x = rowPay p w y := by
  have eq : Hit p x ↔ Hit p y := by
    constructor
    · exact fun h i j hq => (same _ _ hq).symm.trans (h _ _ hq)
    · exact fun h i j hq => (same _ _ hq).trans (h _ _ hq)
  simp only [rowPay, pay, eq]

/-- The extra difference preserves the original contribution for a
    term containing the designated winning row. -/
theorem selfMixed {p : Mask I} {b : I} (h : Win p b) (w : ℝ) :
    mixed b (rowPay p w) = base (rowPay p w) := by
  have vanish (U : Finset I) (hu : U ≠ ∅) : inner b (rowPay p w) U = 0 := by
    obtain ⟨j,hj⟩ := nonempty_iff_ne_empty.mpr hu
    have miss (S : Finset I) : ¬ Hit p (test b U S) := by
      intro a
      exact (((a b j (h j).1).mpr (h j).2).2.resolve_left (fun q => q rfl)) hj
    simp [inner, diff, rowPay, pay, miss]
  rw [mixed, isolate _ vanish]
  simp only [inner, test_empty, base]

def Wide (p : Mask I) :=
  ∃ i b, Win p i ∧ b ≠ i ∧ (∀ j, (b,j) ∈ p.cells) ∧ (∀ r, ∃ j, (r,j) ∈ p.cells)

theorem otherMixed {p : Mask I} {i b : I} (h : Win p i) (ne : b ≠ i)
    (small : ¬ Wide p) (w : ℝ) : mixed b (rowPay p w) = 0 := by
  by_cases full : ∀ j, (b,j) ∈ p.cells
  · have miss : ¬ ∀ r, ∃ j, (r,j) ∈ p.cells := fun a => small ⟨i,b,h,ne,full,a⟩
    obtain ⟨r,hr⟩ := not_forall.mp miss
    have vanish (U : Finset I) : inner b (rowPay p w) U = 0 := by
      apply cancel _ r
      intro S
      apply rowLocal
      intro u v hv
      have ur : u ≠ r := by
        rintro rfl
        exact hr ⟨v,hv⟩
      simp [test, ur]
    simp [mixed, diff, vanish]
  · obtain ⟨j,hj⟩ := not_forall.mp full
    apply cancel _ j
    intro U
    unfold inner
    congr 1
    funext S
    apply rowLocal
    intro u v hv
    by_cases e : u = b
    · subst u
      have vj : v ≠ j := fun eq => hj (eq ▸ hv)
      simp [test, vj]
    · simp [test, e]

/-- A narrow term has exactly its base contribution after summing
    the new contrasts over all free rows. -/
theorem narrowSum {p : Mask I} (small : ¬ Wide p) (w : ℝ) :
    ∑ b, mixed b (rowPay p w) = base (rowPay p w) := by
  by_cases h : ∃ i, Win p i
  · obtain ⟨i,hi⟩ := h
    rw [sum_eq_single_of_mem i (mem_univ i)]
    · exact selfMixed hi w
    · exact fun b _ ne => otherMixed hi ne small w
  · simp [rowPay, h, mixed, base, inner, diff]

theorem baseSum (legal : ∀ t, Legal (P t)) (he : Exact P W) (b : I) :
    ∑ t, base (rowPay (P t) (W t)) = -1 := by
  let g := fun t S => rowPay (P t) (W t) (flat S)
  have eq (S) : ∑ t, g t S = target (flat S) := by
    simpa only [test_empty, g] using rowEquation P W legal he b ∅ S
  change ∑ t, diff (g t) = -1
  rw [← sumDiff]
  simp_rw [eq]
  exact normBase b

theorem mixedSum (legal : ∀ t, Legal (P t)) (he : Exact P W) (b : I) :
    ∑ t, mixed b (rowPay (P t) (W t)) = -1 := by
  let g := fun t => inner b (rowPay (P t) (W t))
  have eq (U) : ∑ t, g t U = inner b target U := by
    let a := fun t S => rowPay (P t) (W t) (test b U S)
    change ∑ t, diff (a t) = _
    rw [← sumDiff]
    simp only [a, rowEquation P W legal he, inner]
  change ∑ t, diff (g t) = -1
  rw [← sumDiff]
  simp_rw [eq]
  exact normMixed b

/-- On all n by n matrices the base sum is -1 but the sum over all
    free rows is -n. Some term of nonzero weight must see two full
    rows of cells and at least one cell in every other row. -/
theorem forced (hn : 2 ≤ Fintype.card I) (legal : ∀ t, Legal (P t)) (he : Exact P W) :
    ∃ t, W t ≠ 0 ∧ Wide (P t) := by
  have pos : 0 < Fintype.card I := by omega
  obtain ⟨i⟩ := Fintype.card_pos_iff.mp pos
  by_contra no
  have eq (t) : ∑ b, mixed b (rowPay (P t) (W t)) = base (rowPay (P t) (W t)) := by
    by_cases z : W t = 0
    · simp [z, mixed, base, inner, diff, rowPay, pay]
    · exact narrowSum (fun a => no ⟨t,z,a⟩) _
  have result : -(Fintype.card I : ℝ) = -1 := by
    calc
      _ = ∑ _ : I, (-1:ℝ) := by simp
      _ = ∑ b, ∑ t, mixed b (rowPay (P t) (W t)) :=
        sum_congr rfl fun b _ => (mixedSum P W legal he b).symm
      _ = ∑ t, ∑ b, mixed b (rowPay (P t) (W t)) := sum_comm
      _ = ∑ t, base (rowPay (P t) (W t)) := sum_congr rfl fun t _ => eq t
      _ = -1 := baseSum P W legal he i
  have bad : Fintype.card I = 1 := Nat.cast_injective (R := ℝ)
    (by simpa using congrArg Neg.neg result)
  omega

theorem countWide {p : Mask I} (h : Wide p) :
    3 * Fintype.card I ≤ p.cells.card + 2 := by
  obtain ⟨i,b,hi,ne,hb,hr⟩ := h
  let rows : Finset I := {b,i}
  have two : rows.card = 2 := by simp [rows, ne]
  let A := rows ×ˢ (univ : Finset I)
  have sub : A ⊆ p.cells := by
    rintro ⟨r,j⟩ h
    have rmem : r ∈ rows := (mem_product.mp h).1
    rcases mem_insert.mp rmem with e | e
    · exact e.symm ▸ hb j
    · exact (mem_singleton.mp e).symm ▸ (hi j).1
  have cover : univ \ rows ⊆ (p.cells \ A).image Prod.fst := by
    intro r h
    obtain ⟨j,hj⟩ := hr r
    exact mem_image.mpr ⟨(r,j), mem_sdiff.mpr
      ⟨hj, fun ha => (mem_sdiff.mp h).2 (mem_product.mp ha).1⟩, rfl⟩
  have size : A.card = 2 * Fintype.card I := by rw [card_product, two, card_univ]
  have B := (card_le_card cover).trans card_image_le
  have C := card_le_card sub
  rw [card_sdiff (subset_univ _), card_univ, two, card_sdiff sub, size] at B
  rw [size] at C
  omega

theorem lower (hn : 2 ≤ Fintype.card I) (legal : ∀ t, Legal (P t)) (he : Exact P W) :
    ∃ t, W t ≠ 0 ∧ 3 * Fintype.card I - 2 ≤ (P t).cells.card := by
  obtain ⟨t,w,h⟩ := forced P W hn legal he
  have bound := countWide h
  exact ⟨t,w,by omega⟩

#print axioms rowEquation
#print axioms narrowSum
#print axioms forced
#print axioms countWide
#print axioms lower

end Lower
