import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Finset.Union
import Mathlib.Tactic.Linarith

namespace WordDisjunctions
open Finset

-- A is the union on the base support (including any constant event).
-- P is the singleton event of the newly added label.
theorem growth (A P : Finset ℕ) (w : ℕ) (pos : 0 < w)
    (low : 3*A.card ≤ w) (high : 2*w ≤ 3*(A ∪ P).card) :
    w ≤ 3*P.card ∧ P ≠ A := by
  have := card_union_le A P
  refine ⟨by omega, ?_⟩
  rintro rfl
  simp only [union_idempotent] at high
  omega

theorem rem (n : ℕ) : (2^n : ℕ) % 3 ≠ 0 := by
  induction n with
  | zero => decide
  | succ n ih =>
    rw [pow_succ]
    omega

-- A single pool per original cell when every word has the same weight
-- and there are two to the power n words.
theorem dyadic (A B : Finset ℕ) (X : ℕ → Finset ℕ) (i n : ℕ)
    (base : ∀ j ∈ B, X j ⊆ A)
    (low : 3*A.card ≤ 2^n) (high : 2*2^n ≤ 3*(A ∪ X i).card) :
    2^n < 3*(X i).card ∧ ∀ j ∈ B, 3*(X j).card ≤ 2^n := by
  have reach := (growth A (X i) (2^n) (pow_pos (by decide) _) low high).1
  have := rem n
  refine ⟨by omega, ?_⟩
  intro j hj
  have := card_le_card (base j hj)
  omega

-- In a general finite population, every large singleton in the base
-- coincides with the entire low event. Separate different events by
-- their names, with both signs allowed at every bit.
theorem signed (A B : Finset ℕ) (X : ℕ → Finset ℕ) (i w n : ℕ)
    (pos : 0 < w) (bits : 0 < n)
    (name : Finset ℕ → ℕ → Bool)
    (different : ∀ j ∈ B, X i ≠ X j → ∃ t < n, name (X i) t ≠ name (X j) t)
    (base : ∀ j ∈ B, X j ⊆ A)
    (low : 3*A.card ≤ w) (high : 2*w ≤ 3*(A ∪ X i).card) :
    ∃ t < n, ∃ b : Bool, (w ≤ 3*(X i).card ∧ name (X i) t = b) ∧
      ∀ j ∈ B, ¬(w ≤ 3*(X j).card ∧ name (X j) t = b) := by
  obtain ⟨large,ne⟩ := growth A (X i) w pos low high
  have eq (j) (hj : j ∈ B) (big : w ≤ 3*(X j).card) : X j = A :=
    eq_of_subset_of_card_le (base j hj) (by omega)
  by_cases yes : ∃ j ∈ B, w ≤ 3*(X j).card
  · obtain ⟨j,hj,big⟩ := yes
    have same := eq j hj big
    obtain ⟨t,ht,away⟩ := different j hj (by rwa [same])
    rw [same] at away
    refine ⟨t,ht,name (X i) t,⟨large,rfl⟩,?_⟩
    intro k hk h
    exact away ((congrArg (fun U => name U t) (eq k hk h.1)).symm.trans h.2).symm
  · refine ⟨0,bits,name (X i) 0,⟨large,rfl⟩,?_⟩
    intro j hj h
    exact yes ⟨j,hj,h.1⟩

-- C is the set of large labels of a cell, f gives their colors.
-- Every base that prevents a witness has a sub-base of size at most two
-- that prevents a witness against every extension.
def live (C : Finset ℕ) (f : ℕ → ℕ) (i : ℕ) (B : Finset ℕ) : Prop :=
  i ∈ C ∧ (∀ j ∈ B, j ∈ C → f i ≠ f j) ∧
    ∀ j ∈ B, j ∈ C → ∀ k ∈ B, k ∈ C → f j = f k

theorem necessary (A B : Finset ℕ) (X : ℕ → Finset ℕ) (I : Finset ℕ) (i w : ℕ)
    (pos : 0 < w) (mem : i ∈ I) (f : ℕ → ℕ)
    (colors : ∀ j k, f j = f k ↔ X j = X k)
    (base : ∀ j ∈ B, X j ⊆ A)
    (low : 3*A.card ≤ w) (high : 2*w ≤ 3*(A ∪ X i).card) :
    live (I.filter fun j => w ≤ 3*(X j).card) f i B := by
  obtain ⟨large,ne⟩ := growth A (X i) w pos low high
  have eq (j) (hj : j ∈ B) (big : w ≤ 3*(X j).card) : X j = A :=
    eq_of_subset_of_card_le (base j hj) (by omega)
  refine ⟨mem_filter.mpr ⟨mem,large⟩,?_,?_⟩
  · intro j hj h same
    exact ne (((colors i j).mp same).trans (eq j hj (mem_filter.mp h).2))
  · intro j hj h k hk u
    exact (colors j k).mpr ((eq j hj (mem_filter.mp h).2).trans
      (eq k hk (mem_filter.mp u).2).symm)

theorem block (C B : Finset ℕ) (f : ℕ → ℕ) (i : ℕ) (dead : ¬live C f i B) :
    ∃ R ⊆ B, R.card ≤ 2 ∧ ∀ T : Finset ℕ, R ⊆ T → ¬live C f i T := by
  by_cases yes : i ∈ C
  · by_cases diff : ∀ j ∈ B, j ∈ C → f i ≠ f j
    · have fail : ¬∀ j ∈ B, j ∈ C → ∀ k ∈ B, k ∈ C → f j = f k :=
        fun h => dead ⟨yes,diff,h⟩
      push_neg at fail
      obtain ⟨j,hj,h,k,hk,u,ne⟩ := fail
      refine ⟨{j,k}, insert_subset_iff.mpr ⟨hj, singleton_subset_iff.mpr hk⟩, ?_, ?_⟩
      · exact (card_insert_le _ _).trans (by simp)
      · intro T sub act
        exact ne (act.2.2 j (sub (by simp)) h k (sub (by simp)) u)
    · push_neg at diff
      obtain ⟨j,hj,h,eq⟩ := diff
      refine ⟨{j},by simp [hj],by simp,?_⟩
      intro T sub act
      exact act.2.1 j (sub (by simp)) h eq
  · exact ⟨∅,empty_subset _,by simp,fun _ _ h => yes h.1⟩

-- A cell cannot be live at three different times in a single ordering.
theorem three (C B D F : Finset ℕ) (f : ℕ → ℕ) (i j k : ℕ)
    (hi : live C f i B) (hj : live C f j D) (hk : live C f k F)
    (a : i ∈ D) (b : i ∈ F) (c : j ∈ F) : False :=
  hj.2.1 i a hi.1 (hk.2.2 j c hj.1 i b hi.1)

-- Charge at most two competitors for each nonprivate cell removed.
theorem increment (P X : Finset ℕ) (A : Finset ℕ → Finset ℕ) (t d : ℕ)
    (sub : P ⊆ X) (few : P.card < d) (priv : (A X).card < t)
    (need : ∀ Q ⊆ X, Q.card < d → t ≤ (A Q).card)
    (mono : ∀ Q, P ⊆ Q → A Q ⊆ A P)
    (kill : ∀ x ∈ A P \ A X, ∃ R ⊆ X, R.card ≤ 2 ∧
      ∀ Q, R ⊆ Q → x ∉ A Q) :
    t + (d-1-P.card)/2 ≤ (A P).card := by
  have := need P sub few
  by_contra! small
  have enough : (A P).card-t+1 ≤ (A P \ A X).card :=
    le_trans (by omega) (le_card_sdiff _ _)
  obtain ⟨D,avail,size⟩ := exists_subset_card_eq enough
  have pick (x) (hx : x ∈ D) := kill x (avail hx)
  choose! R hr using pick
  let Q := P ∪ D.biUnion R
  have fit : Q ⊆ X := union_subset sub (biUnion_subset.mpr (fun x hx => (hr x hx).1))
  have cost : (D.biUnion R).card ≤ D.card * 2 := by
    calc
      _ ≤ ∑ x ∈ D, (R x).card := card_biUnion_le
      _ ≤ ∑ _x ∈ D, 2 := sum_le_sum (fun x hx => (hr x hx).2.1)
      _ = _ := sum_const_nat (fun _ _ => rfl)
  have bill := card_union_le P (D.biUnion R)
  have lim : Q.card < d := by unfold Q; omega
  have missed : D ⊆ A P \ A Q := by
    intro x hx
    exact mem_sdiff.mpr ⟨(mem_sdiff.mp (avail hx)).1,
      (hr x hx).2.2 Q ((subset_biUnion_of_mem R hx).trans subset_union_right)⟩
  have hit := card_le_card missed
  rw [card_sdiff (mono Q subset_union_left)] at hit
  have := need Q fit lim
  omega

#print axioms growth
#print axioms rem
#print axioms dyadic
#print axioms signed
#print axioms necessary
#print axioms block
#print axioms three
#print axioms increment
end WordDisjunctions
