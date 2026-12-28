import Lines

/-! The leading coefficient also fixes the partition into parallel lines.
All maps between the two fields are plain embeddings of types. -/
namespace Minimum
open Finset
open scoped Classical
noncomputable section

abbrev Seed (K L : Type) := K × L × L
abbrev Point (U K L : Type) := (U × K) × L

structure Grid (U K L : Type) where
  row : U ↪ K
  slot : U × K ↪ L
  lead : K ↪ L
  rows : Finset U
  lines : Finset K

namespace Grid
variable {U K L : Type} [Field K] [Field L] (A : Grid U K L)

def value (s : Seed K L) (z : L) : L := A.lead s.1 * z^2 + s.2.1 * z + s.2.2

def point (s : Seed K L) (j : K) (u : U) : Point U K L :=
  let w := (u,s.1 * A.row u + j)
  (w,A.value s (A.slot w))

def group (s : Seed K L) (j : K) := A.rows.image (A.point s j)
def groups (s : Seed K L) := A.lines.image (A.group s)
def On (s : Seed K L) (w : Point U K L) := A.value s (A.slot w.1) = w.2

lemma height (s : Seed K L) (j : K) : (A.group s j).card = A.rows.card :=
  card_image_of_injective _ fun _ _ h => congrArg (fun w : Point U K L => w.1.1) h

variable {A} {s t : Seed K L} {w v u : Point U K L} {j k : K}

lemma contact (hw : w ∈ A.group s j) : A.On s w := by
  obtain ⟨_,_,rfl⟩ := mem_image.mp hw
  rfl

lemma intercept (hw : w ∈ A.group s j) : s.1 * A.row w.1.1 + j = w.1.2 := by
  obtain ⟨_,_,rfl⟩ := mem_image.mp hw
  rfl

theorem separate (A : Grid U K L) (s : Seed K L) {j k : K} (e : j ≠ k) :
    Disjoint (A.group s j) (A.group s k) := by
  refine disjoint_left.mpr fun w h h' => e ?_
  exact add_left_cancel ((intercept h).trans (intercept h').symm)

theorem count (A : Grid U K L) (s : Seed K L) (hg : A.rows.Nonempty) :
    (A.groups s).card = A.lines.card := by
  refine card_image_of_injective _ fun j k h => ?_
  obtain ⟨r,hr⟩ := hg
  have hw : A.point s j r ∈ A.group s j := mem_image_of_mem _ hr
  exact Classical.byContradiction fun e =>
    disjoint_left.mp (A.separate s e) hw (h ▸ hw)

omit [Field K] in
lemma distinct (hw : A.On s w) (hv : A.On s v) (ne : w ≠ v) :
    A.slot w.1 ≠ A.slot v.1 := by
  intro h
  apply ne
  exact Prod.ext (A.slot.injective h) (by rw [← hw,← hv,h])

lemma onLine (hw : w ∈ A.group s j) :
    (A.row w.1.1, w.1.2) ∈ Rare.sampled (A.rows.image A.row) (s.1,j) := by
  obtain ⟨r,hr,rfl⟩ := mem_image.mp hw
  exact mem_image.mpr ⟨A.row r,mem_image_of_mem _ hr,rfl⟩

lemma slope (hw : w ∈ A.group s j) (hv : v ∈ A.group s j) (ne : w ≠ v)
    (tw : w ∈ A.group t k) (tv : v ∈ A.group t k) : s.1 = t.1 := by
  have neq : (A.row w.1.1, w.1.2) ≠ (A.row v.1.1, v.1.2) := by
    intro h
    apply distinct (contact hw) (contact hv) ne
    have right := congrArg Prod.snd h
    exact congrArg A.slot (Prod.ext (A.row.injective (congrArg Prod.fst h)) right)
  have line := Rare.unique_line (onLine hw) (onLine hv) neq (onLine tw) (onLine tv)
  have a := congrArg Prod.fst line
  exact a

omit [Field K] in
lemma secant (sw : A.On s w) (sv : A.On s v) (tw : A.On t w) (tv : A.On t v)
    (ne : w ≠ v) :
    (A.lead s.1 - A.lead t.1) * (A.slot w.1 + A.slot v.1) + (s.2.1 - t.2.1) = 0 := by
  have cut := sub_ne_zero.mpr (distinct sw sv ne)
  unfold On value at sw sv tw tv
  apply (mul_eq_zero.mp (show
    ((A.lead s.1 - A.lead t.1) * (A.slot w.1 + A.slot v.1) + (s.2.1 - t.2.1)) *
       (A.slot w.1 - A.slot v.1) = 0 by
    linear_combination sw - sv - tw + tv)).resolve_right cut

omit [Field K] in
lemma three (sw : A.On s w) (sv : A.On s v) (su : A.On s u)
    (tw : A.On t w) (tv : A.On t v) (tu : A.On t u)
    (wv : w ≠ v) (wu : w ≠ u) (vu : v ≠ u) : s.1 = t.1 := by
  apply A.lead.injective
  apply sub_eq_zero.mp
  exact (mul_eq_zero.mp (show (A.lead s.1 - A.lead t.1) * (A.slot v.1 - A.slot u.1) = 0 by
    linear_combination (secant sw sv tw tv wv) - (secant sw su tw tu wu))).resolve_right
      (sub_ne_zero.mpr (distinct sv su vu))

omit [Field K] in
lemma recover (sw : A.On s w) (sv : A.On s v) (tw : A.On t w) (tv : A.On t v)
    (ne : w ≠ v) (e : s.1 = t.1) : s = t := by
  have eq := secant sw sv tw tv ne
  rw [e,sub_self,zero_mul,zero_add] at eq
  have b := sub_eq_zero.mp eq
  have agree := sw.trans tw.symm
  unfold value at agree
  rw [e,b] at agree
  exact Prod.ext e (Prod.ext b (add_left_cancel agree))

/-- A weaker condition than even intersection suffices. Each difference has a second
difference in the same group, and there are no outside differences. -/
def Witness (A : Grid U K L) (s : Seed K L) (D : Finset (Point U K L)) : Prop :=
  ∀ w ∈ D, ∃ j ∈ A.lines, w ∈ A.group s j ∧ ∃ v ∈ D, v ∈ A.group s j ∧ w ≠ v

lemma Witness.onGraph {D : Finset (Point U K L)} (h : A.Witness s D) (hw : w ∈ D) :
    A.On s w := by
  obtain ⟨_,_,hs,_⟩ := h w hw
  exact contact hs

theorem unique {D : Finset (Point U K L)} (pos : D.Nonempty)
    (hs : A.Witness s D) (ht : A.Witness t D) : s = t := by
  obtain ⟨w,hw⟩ := pos
  obtain ⟨j,_,sw,v,hv,sv,wv⟩ := hs w hw
  obtain ⟨k,_,tw,u,hu,tu,wu⟩ := ht w hw
  have tv := ht.onGraph hv
  refine recover (contact sw) (contact sv) (contact tw) tv wv ?_
  by_cases vu : v = u
  · subst u
    exact slope sw sv wv tw tu
  exact three (contact sw) (contact sv) (hs.onGraph hu) (contact tw) tv (contact tu) wv wu vu

#print axioms separate
#print axioms count
#print axioms unique
end Grid
end
end Minimum
