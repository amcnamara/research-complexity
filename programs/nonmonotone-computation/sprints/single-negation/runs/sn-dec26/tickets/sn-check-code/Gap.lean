import Mathlib.Data.Finset.Card
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Sets

open Finset
open scoped Classical
namespace BankGap

variable {I : Type*} [Fintype I] [DecidableEq I]
abbrev Test (I : Type*) := Finset I → Prop
def inc (u : Test I) := ∀ ⦃s t⦄, s ⊆ t → u s → u t
def cross (a b : ℕ) (u v : Test I) := ∀ s t : Finset I,
  s.card ≤ a → t.card ≤ b → u s → v t → ¬ Disjoint s t

noncomputable def votes (u : Test I) (y : Finset I) : Finset I :=
  univ.filter (fun i => u (insert i y))

-- Threshold on the results of setting each single label to one.
def roundTest (v : Test I) (b : ℕ) : ℕ → Test I
  | 0 => fun y => ¬ v yᶜ
  | j+1 => fun y => b < (votes (roundTest v b j) y).card

variable {a b : ℕ} {u v : Test I}

theorem increasing (pos : inc v) (j : ℕ) : inc (roundTest v b j) := by
  induction j with
  | zero =>
    intro s t st off vt
    exact off (pos (compl_subset_compl.mpr st) vt)
  | succ j ih =>
    intro s t st ok
    have sub : votes (roundTest v b j) s ⊆ votes (roundTest v b j) t := by
      intro i hi
      exact mem_filter.mpr ⟨mem_univ _, ih (insert_subset_insert i st)
        (mem_filter.mp hi).2⟩
    exact Nat.lt_of_lt_of_le ok (card_le_card sub)

-- Every false witness survives any number of rounds.
theorem reject (pos : inc v) (t : Finset I) (short : t.card ≤ b) (vt : v t)
    (j : ℕ) (y : Finset I) (avoid : Disjoint y t) : ¬roundTest v b j y := by
  induction j generalizing y with
  | zero =>
    have sub : t ⊆ yᶜ := fun _ hi => mem_compl.mpr (disjoint_right.mp avoid hi)
    exact fun h => h (pos sub vt)
  | succ j ih =>
    have sub : votes (roundTest v b j) y ⊆ t := by
      intro i hi
      by_contra absent
      have d : Disjoint (insert i y) t := by
        refine disjoint_left.mpr ?_
        intro k hk
        rcases mem_insert.mp hk with rfl | old
        · exact absent
        · exact disjoint_left.mp avoid old
      exact ih _ d (mem_filter.mp hi).2
    exact Nat.not_lt_of_ge ((card_le_card sub).trans short)

-- One more layer is guaranteed on the true side at every round.
theorem accept (link : cross a b u v) (enough : b < Fintype.card I)
    (s : Finset I) (short : s.card ≤ a) (us : u s)
    (j : ℕ) (y : Finset I) (sub : s ⊆ y)
    (near : Fintype.card I ≤ y.card + b + j) : roundTest v b j y := by
  induction j generalizing y with
  | zero =>
    have size : yᶜ.card ≤ b := by rw [card_compl]; omega
    have dis : Disjoint s yᶜ := disjoint_left.mpr
      (fun _ hi h => mem_compl.mp h (sub hi))
    exact fun vy => link s yᶜ short size us vy dis
  | succ j ih =>
    have ok (i : I) (h : Fintype.card I ≤ (insert i y).card + b + j) :
        i ∈ votes (roundTest v b j) y :=
      mem_filter.mpr ⟨mem_univ _, ih _ (sub.trans (subset_insert _ _)) h⟩
    by_cases large : Fintype.card I ≤ y.card + b + j
    · have all : univ ⊆ votes (roundTest v b j) y := by
        intro i _
        apply ok
        have more : y.card ≤ (insert i y).card := card_le_card (subset_insert _ _)
        omega
      have count := card_le_card all
      rw [card_univ] at count
      exact Nat.lt_of_lt_of_le enough count
    · have outside : yᶜ ⊆ votes (roundTest v b j) y := by
        intro i hi
        apply ok
        rw [card_insert_of_not_mem (mem_compl.mp hi)]
        omega
      have count := card_le_card outside
      rw [card_compl] at count
      unfold roundTest
      omega

-- Covers crossing from any low lower word to any high upper word.
theorem transfer (d : ℕ) (size : a + b + 1 + d = Fintype.card I)
    (link : cross a b u v) (s y : Finset I)
    (lo : s.card ≤ a) (hi : a < y.card) (sy : s ⊆ y) (us : u s) :
    roundTest v b d y := by
  exact accept link (by omega) s lo us d y sy (by omega)

#print axioms increasing
#print axioms reject
#print axioms accept
#print axioms transfer
end BankGap

namespace BankGap

/-- The whole port cube, with arbitrary values even on the repeated
    and padded positions. pad is the number of one-padding positions.
    raw is the number of original positions. -/
structure Ports (I X : Type*) where
  pad : ℕ
  raw : ℕ
  wt : X → ℕ
  le : X → X → Prop
  ones : X → Prop
  spill : X → Prop
  lower : X → Finset I
  upper : X → Finset I
  upOnes : ∀ x y, le x y → ones x → ones y
  upSpill : ∀ x y, le x y → spill x → spill y
  upLower : ∀ x y, le x y → lower x ⊆ lower y
  upUpper : ∀ x y, le x y → upper x ⊆ upper y
  within : ∀ x, lower x ⊆ upper x
  loCount : ∀ x, ones x → pad + (raw+1)*(lower x).card ≤ wt x
  hiCount : ∀ x, ¬spill x → wt x ≤ pad + raw + (raw+1)*(upper x).card

variable {I X : Type*} [Fintype I] [DecidableEq I]
variable {u v : Test I} {a b d : ℕ}
variable (p : Ports I X)

def high (a : ℕ) (x : X) := p.pad + (p.raw+1)*(a+1) ≤ p.wt x
def top (v : Test I) (b d : ℕ) (x : X) :=
  p.spill x ∨ (p.ones x ∧ roundTest v b d (p.upper x))
def out (u v : Test I) (a b d : ℕ) (x : X) :=
  top p v b d x ∨ ((top p v b d x ∨ (p.ones x ∧ u (p.lower x))) ∧ ¬high p a x)

omit [Fintype I] [DecidableEq I] in
theorem lowCount {x : X} (hx : p.ones x) (small : ¬high p a x) :
    (p.lower x).card ≤ a := by
  by_contra gt
  have h := Nat.mul_le_mul_left (p.raw+1) (show a+1 ≤ (p.lower x).card by omega)
  exact small ((Nat.add_le_add_left h p.pad).trans (p.loCount x hx))

omit [Fintype I] [DecidableEq I] in
theorem highCount {x : X} (hx : ¬p.spill x) (large : high p a x) :
    a < (p.upper x).card := by
  by_contra le
  have h := Nat.mul_le_mul_left (p.raw+1) (Nat.le_of_not_gt le)
  have bound := p.hiCount x hx
  unfold high at large
  rw [Nat.mul_succ] at large
  omega

theorem total (posU : inc u) (posV : inc v) (link : cross a b u v)
    (size : a + b + 1 + d = Fintype.card I) (x y : X) (xy : p.le x y) :
    out p u v a b d x → out p u v a b d y := by
  have pass : top p v b d x → top p v b d y := by
    rintro (bad | ⟨ok,r⟩)
    · exact .inl (p.upSpill x y xy bad)
    · exact .inr ⟨p.upOnes x y xy ok,increasing posV d (p.upUpper x y xy) r⟩
  rintro (t | ⟨t | ⟨on,h⟩,low⟩)
  · exact .inl (pass t)
  · exact .inl (pass t)
  have full := p.upOnes x y xy on
  by_cases cut : high p a y
  · by_cases spill : p.spill y
    · exact .inl (.inl spill)
    exact .inl (.inr ⟨full,transfer d size link _ _ (lowCount p on low)
      (highCount p spill cut) ((p.upLower x y xy).trans (p.within y)) h⟩)
  · exact .inr ⟨.inr ⟨full,posU (p.upLower x y xy) h⟩,cut⟩

-- Positive coverage on encoded words, including a tie at the cutoff.
theorem trueCode (posU : inc u) (link : cross a b u v)
    (size : a + b + 1 + d = Fintype.card I)
    (x : X) (on : p.ones x) (clean : ¬p.spill x)
    (s : Finset I) (sub : s ⊆ p.lower x) (short : s.card ≤ a) (h : u s) :
    out p u v a b d x := by
  by_cases cut : high p a x
  · exact .inl (.inr ⟨on,transfer d size link s _ short
      (highCount p clean cut) (sub.trans (p.within x)) h⟩)
  · exact .inr ⟨.inr ⟨on,posU sub h⟩,cut⟩

-- Only disjointness of the second witness from the upper labels is used.
theorem falseCode (posV : inc v) (link : cross a b u v)
    (x : X) (clean : ¬p.spill x) (t : Finset I)
    (avoid : Disjoint (p.upper x) t) (short : t.card ≤ b) (h : v t) :
    ¬out p u v a b d x := by
  have fail : ¬top p v b d x := by
    rintro (bad | ⟨_,r⟩)
    · exact clean bad
    · exact reject posV t short h d _ avoid r
  rintro (topx | ⟨topx | ⟨on,us⟩,low⟩)
  · exact fail topx
  · exact fail topx
  · exact link _ _ (lowCount p on low) short us h (disjoint_of_subset_left (p.within x) avoid)

#print axioms lowCount
#print axioms highCount
#print axioms total
#print axioms trueCode
#print axioms falseCode
end BankGap
