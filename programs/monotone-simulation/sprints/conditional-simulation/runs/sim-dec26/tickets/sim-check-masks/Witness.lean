import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Fintype.Card
import Mathlib.Algebra.BigOperators.Group.Finset.Basic

/-!
Concrete masks, arbitrary overlaps and exact clipping. This file uses a cut p
of a unary score. A separated witness certifies every p up to the weight.
Only the cut p = a at the root is needed for the requested output a.
-/
namespace Witness
open Finset
variable {m J : ℕ}
abbrev Word (m : ℕ) := Finset (Fin m)
abbrev Book (m J : ℕ) := Fin J → Word m

def Sep (U : Book m J) (S : Word m) : Prop :=
  ∀ i, i ∉ S → ∃ j, i ∈ U j ∧ Disjoint S (U j)

def keep (U : Book m J) (x : Word m) (I : Word J) : Word m :=
  x \ I.biUnion U

theorem next (U : Book m J) (x : Word m) (I : Word J) (j : Fin J) :
    keep U x (insert j I) = keep U x I \ U j := by
  ext i
  simp [keep, not_or, and_left_comm, and_comm, and_assoc]

/-- P receives the live word and its proposed list of negative literals.
    No truth-table assumption at inconsistent signs. -/
structure Signed (f : Word m → Prop) where
  P : Word m → (Fin m → Prop) → Prop
  exactOn : ∀ z, P z (fun i => i ∉ z) ↔ f z
  pos : ∀ z N N', (∀ i, N i → N' i) → P z N → P z N'

variable {f : Word m → Prop} (C : Signed f)
    (U : Book m J) (x : Word m)

def cut : ℕ → Word J → ℕ → Prop
  | 0, I, p =>
    let z := keep U x I
    p ≤ z.card ∧ C.P z (fun i => p ≤ (z.erase i).card)
  | r+1, I, p =>
    let z := keep U x I
    p ≤ z.card ∧ C.P z (fun i => i ∈ I.biUnion U ∨
      ∃ j, j ∉ I ∧ i ∈ U j ∧
        ∃ q ≤ p, p ≤ q + ((z ∩ U j).erase i).card ∧ cut r (insert j I) q)

/-- Induction at all thresholds up to the actual weight. The same witness
    survives. No restriction on how many other ones a mask erases. -/
theorem lower (mono : ∀ u v, u ⊆ v → f u → f v)
    {S : Word m} (yes : f S) (sep : Sep U S)
    (r : ℕ) (I : Word J) (p : ℕ) (sub : S ⊆ keep U x I)
    (le : p ≤ (keep U x I).card) : cut C U x r I p := by
  induction r generalizing I p with
  | zero =>
    rw [cut]
    refine ⟨le, C.pos _ _ _ ?_ ((C.exactOn _).mpr (mono _ _ sub yes))⟩
    intro i off
    rwa [erase_eq_of_not_mem off]
  | succ r ih =>
    rw [cut]
    refine ⟨le, C.pos _ _ _ ?_ ((C.exactOn _).mpr (mono _ _ sub yes))⟩
    intro i off
    by_cases dead : i ∈ I.biUnion U
    · exact .inl dead
    obtain ⟨j, hit, avoid⟩ := sep i (fun h => off (sub h))
    have fresh : j ∉ I := fun h => dead (mem_biUnion.mpr ⟨j, h, hit⟩)
    have live : S ⊆ keep U x (insert j I) := by
      rw [next]
      exact fun _ h => mem_sdiff.mpr ⟨sub h, disjoint_left.mp avoid h⟩
    have omitted : i ∉ keep U x I ∩ U j := fun h => off (mem_inter.mp h).1
    let q := p - (keep U x I ∩ U j).card
    have count := card_sdiff_add_card_inter (keep U x I) (U j)
    refine .inr ⟨j, fresh, hit, q, Nat.sub_le _ _, ?_, ih _ q live ?_⟩
    · rw [erase_eq_of_not_mem omitted]
      unfold q
      omega
    · rw [next]
      unfold q
      omega

/-- A passed cut at a no word implies strictly more than p+r live ones. -/
theorem upper (mono : ∀ u v, u ⊆ v → f u → f v)
    (r : ℕ) (I : Word J) (p : ℕ) (hit : cut C U x r I p)
    (no : ¬f (keep U x I)) : p+r < (keep U x I).card := by
  induction r generalizing I p with
  | zero =>
    rw [cut] at hit
    by_contra! fail
    apply no
    apply (C.exactOn _).mp
    refine C.pos _ _ _ ?_ hit.2
    intro i flag on
    have := card_erase_add_one on
    omega
  | succ r ih =>
    rw [cut] at hit
    by_contra! fail
    apply no
    apply (C.exactOn _).mp
    refine C.pos _ _ _ ?_ hit.2
    rintro i (dead | ⟨j, _, inside, q, _, enough, child⟩) on
    · exact (mem_sdiff.mp on).2 dead
    have small : keep U x (insert j I) ⊆ keep U x I := by
      rw [next]
      exact sdiff_subset
    have force := ih _ q child (fun h => no (mono _ _ small h))
    rw [next] at force
    have pay := card_erase_add_one (mem_inter.mpr ⟨on, inside⟩)
    have count := card_sdiff_add_card_inter (keep U x I) (U j)
    omega

def answer (books : Fin (m+1) → Book m J) (a d : ℕ) : Prop :=
  a+d < x.card ∨ ∃ b, cut C (books b) x d ∅ a

/-- One cut at each start suffices. This covers constant functions, d = 0,
    d > J and truncated intervals, including both tails outside the band. -/
theorem clip (mono : ∀ u v, u ⊆ v → f u → f v)
    (k : ℕ) (short : ∀ y, f y → ∃ S ⊆ y, S.card ≤ k ∧ f S)
    (books : Fin (m+1) → Book m J)
    (cover : ∀ S, S.card ≤ k → ∃ b, Sep (books b) S) (a d : ℕ) :
    answer C x books a d ↔ a+d < x.card ∨ (a ≤ x.card ∧ f x) := by
  constructor
  · rintro (tail | ⟨b, hit⟩)
    · exact .inl tail
    by_cases yes : f x
    · right
      refine ⟨?_, yes⟩
      have guard : ∀ r, cut C (books b) x r ∅ a → a ≤ x.card := by
        intro r h
        cases r <;> rw [cut] at h <;> simpa [keep] using h.1
      exact guard d hit
    left
    have h := upper C (books b) x mono d ∅ a hit (by simpa [keep] using yes)
    simpa [keep] using h
  · rintro (tail | ⟨le, yes⟩)
    · exact .inl tail
    obtain ⟨S, hs, small, valid⟩ := short x yes
    obtain ⟨b, good⟩ := cover S small
    exact .inr ⟨b, lower C (books b) x mono valid good d ∅ a
      (by simpa [keep] using hs) (by simpa [keep] using le)⟩

/-- States in the shared DAG are keyed by I and p within each dictionary.
    The remaining depth is d - I.card. The union is over sets of indices
    even if the masks themselves repeat. -/
def keys (J d : ℕ) : Finset (Word J) :=
  (range (min d J + 1)).biUnion fun n => powersetCard n univ

theorem key_iff (I : Word J) (d : ℕ) : I ∈ keys J d ↔ I.card ≤ d := by
  have h : I.card ≤ J := by simpa using card_le_univ I
  simp only [keys, mem_biUnion, mem_range, mem_powersetCard, subset_univ, true_and]
  constructor
  · rintro ⟨j, hj, rfl⟩
    omega
  · exact fun hi => ⟨I.card, by omega, rfl⟩

theorem count (J d : ℕ) : (keys J d).card =
    ∑ n ∈ range (min d J + 1), J.choose n := by
  unfold keys
  rw [card_biUnion]
  · simp [card_powersetCard]
  · intro i _ j _ ne
    apply disjoint_left.mpr
    intro I hi hj
    exact ne ((mem_powersetCard.mp hi).2.symm.trans (mem_powersetCard.mp hj).2)

theorem dependency (d : ℕ) (I : Word J) (j : Fin J) (fresh : j ∉ I)
    (step : I.card < d) :
    insert j I ∈ keys J d ∧ (insert j I).card = I.card+1 ∧
    d - (insert j I).card + 1 = d - I.card ∧
    keep U x (insert j I) = keep U x I \ U j := by
  refine ⟨?_, card_insert_of_not_mem fresh, ?_, next U x I j⟩
  · rw [key_iff, card_insert_of_not_mem fresh]
    omega
  · rw [card_insert_of_not_mem fresh]
    omega

#print axioms lower
#print axioms upper
#print axioms clip
#print axioms count
#print axioms dependency

end Witness
