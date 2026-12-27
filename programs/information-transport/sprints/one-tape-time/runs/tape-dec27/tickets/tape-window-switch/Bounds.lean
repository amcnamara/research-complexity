import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Finset.SDiff
import Mathlib.Data.Nat.Choose.Basic
import Mathlib.Tactic.Choose
import Mathlib.Tactic.Push
open Finset

/-! Index words and possible timed single-step records by naturals.
A fixed start determines a single support for each word occurring in
its assigned catalogues. Only those words matter below. -/
namespace WindowLower

def Apart (Y R : Finset ℕ) (S : ℕ → Finset ℕ) (r : ℕ) : Prop :=
  ∀ x ∈ Y, ∀ A : Finset ℕ, A ⊆ Y → x ∉ A → A.card ≤ r →
    ∃ j ∈ R, j ∈ S x ∧ ∀ y ∈ A, j ∉ S y

/-- Bassalygo's elementary lower bound for disjunct matrices. -/
theorem count (r : ℕ) (Y R : Finset ℕ) (S : ℕ → Finset ℕ)
    (sep : Apart Y R S r) : Y.card ≤ R.card ∨ (r+2).choose 2 ≤ R.card := by
  induction r generalizing Y R with
  | zero =>
    by_cases e : Y = ∅
    · simp [e]
    obtain ⟨x,hx⟩ := nonempty_iff_ne_empty.mpr e
    obtain ⟨j,hj,_⟩ := sep x hx ∅ (empty_subset _) (by simp) (by simp)
    exact Or.inr (show 1 ≤ R.card from card_pos.mpr ⟨j,hj⟩)
  | succ d ih =>
    by_cases own : ∀ x ∈ Y, ∃ j ∈ R, j ∈ S x ∧ ∀ y ∈ Y, j ∈ S y → y = x
    · choose! f fr fs fu using own
      left
      apply card_le_card_of_injOn f fr
      intro x hx y hy eq
      exact fu y hy x hx (eq ▸ fs x hx)
    push_neg at own
    obtain ⟨x, hx, other⟩ := own
    have heavy : d+1 < (R ∩ S x).card := by
      by_contra! light
      have cover : ∀ j ∈ R ∩ S x, ∃ y ∈ Y, j ∈ S y ∧ y ≠ x := by
        intro j hj
        exact other j (mem_inter.mp hj).1 (mem_inter.mp hj).2
      choose! g gy gs gn using cover
      let A := (R ∩ S x).image g
      have sub : A ⊆ Y := by
        intro y hy
        obtain ⟨j, hj, rfl⟩ := mem_image.mp hy
        exact gy j hj
      have avoid : x ∉ A := by
        intro xt
        obtain ⟨j,hj,e⟩ := mem_image.mp xt
        exact gn j hj e
      obtain ⟨j, rj, sj, miss⟩ := sep x hx A sub avoid (card_image_le.trans light)
      have hj := mem_inter.mpr ⟨rj,sj⟩
      exact miss (g j) (mem_image_of_mem g hj) (gs j hj)
    have reduced : Apart (Y.erase x) (R \ S x) S d := by
      intro y hy A sub avoid lim
      obtain ⟨ne, yy⟩ := mem_erase.mp hy
      have sub' := insert_subset hx (sub.trans (erase_subset _ _))
      obtain ⟨j, rj, sj, miss⟩ :=
        sep y yy (insert x A) sub' (by simp [ne, avoid])
          ((card_insert_le _ _).trans (Nat.add_le_add_right lim 1))
      refine ⟨j, mem_sdiff.mpr ⟨rj, miss x (mem_insert_self _ _)⟩, sj, ?_⟩
      exact fun z hz => miss z (mem_insert_of_mem hz)
    have tot := card_sdiff_add_card_inter R (S x)
    have yc := card_erase_add_one hx
    have step : (d.succ+2).choose 2 = (d+2) + (d+2).choose 2 := by
      rw [show d.succ+2 = (d+2).succ from rfl, Nat.choose_succ_succ, Nat.choose_one_right]
    rw [step]
    rcases ih _ _ reduced with yc' | rc' <;> omega

def Replaceable (C : Finset (Finset ℕ)) (Y : Finset ℕ) : Prop :=
  ∀ x ∈ Y, ∃ Z ∈ C, Z ≠ Y ∧ Y.erase x ⊆ Z

/-- A class with no replaceable catalogue has an injective deletion map. -/
theorem deletion (C : Finset (Finset ℕ)) (U : Finset ℕ) (m : ℕ)
    (uniform : ∀ Y ∈ C, Y ⊆ U ∧ Y.card = m)
    (bad : ∀ Y ∈ C, ¬Replaceable C Y) :
    C.card ≤ (U.powersetCard (m-1)).card := by
  unfold Replaceable at bad
  push_neg at bad
  choose! f fy unique using bad
  apply card_le_card_of_injOn (fun Y => Y.erase (f Y))
  · intro Y hy
    exact mem_powersetCard.mpr ⟨(erase_subset _ _).trans (uniform Y hy).1,
      by rw [card_erase_of_mem (fy Y hy), (uniform Y hy).2]⟩
  intro Y hy Z hz e
  by_contra ne
  apply unique Y hy Z hz (Ne.symm ne)
  change Y.erase (f Y) = Z.erase (f Z) at e
  rw [e]
  exact erase_subset _ _

/-- Only other words which already occur in the class have to be tested. -/
def Closed (C : Finset (Finset ℕ)) (S : ℕ → Finset ℕ) (r : ℕ) : Prop :=
  ∀ Y ∈ C, ∀ x ∈ Y, ∀ Z ∈ C, ∀ A : Finset ℕ, A ⊆ Z → A.card ≤ r →
    (∀ j ∈ S x, ∃ y ∈ A, j ∈ S y) → x ∈ Z

theorem force {C : Finset (Finset ℕ)} {m r : ℕ} {S : ℕ → Finset ℕ}
    (size : ∀ X ∈ C, X.card = m) (safe : Closed C S r)
    {Y : Finset ℕ} (hy : Y ∈ C) (alt : Replaceable C Y) :
    Y.card ≤ (Y.biUnion S).card ∨ (r+2).choose 2 ≤ (Y.biUnion S).card := by
  apply count r Y _ S
  intro x hx A sub avoid lim
  obtain ⟨Z, hz, ne, incl⟩ := alt x hx
  have subset : A ⊆ Z := by
    intro y ay
    apply incl
    exact mem_erase.mpr ⟨fun e => avoid (e ▸ ay), sub ay⟩
  by_contra! no
  have xz : x ∈ Z := by
    apply safe Y hy x hx Z hz A subset lim
    intro j sj
    exact no j (mem_biUnion.mpr ⟨x,hx,sj⟩) sj
  have all : Y ⊆ Z := by
    intro y yy
    by_cases eq : y = x
    · exact eq.symm ▸ xz
    exact incl (mem_erase.mpr ⟨eq,yy⟩)
  exact ne (eq_of_subset_of_card_le all (by rw [size Y hy, size Z hz])).symm

#print axioms count
#print axioms deletion
#print axioms force

end WindowLower
