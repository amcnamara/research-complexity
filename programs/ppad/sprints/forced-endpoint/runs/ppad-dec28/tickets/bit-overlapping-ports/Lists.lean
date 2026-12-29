import Mathlib.Data.Fintype.Card
import Mathlib.Data.Finset.Union
import Mathlib.Tactic.Ring

namespace ChargeLists

/- All non-spine observations have at most two outcomes. A spine
observation is a comparison with the same hidden vertical position. -/
inductive Test (A R : Type) : ℕ → Type where
  | stop : R → Test A R 0
  | bit {p : ℕ} : (A → Bool) → Test A R p → Test A R p → Test A R (p+1)
  | level {p : ℕ} : ℕ → Test A R p → Test A R p → Test A R p → Test A R (p+1)

namespace Test

variable {A R : Type} {p : ℕ}

def run (v : A → ℕ) (x : A) : {n : ℕ} → Test A R n → R
  | _, stop r => r
  | _, bit f l h => if f x then run v x h else run v x l
  | _, level c l h e =>
    if v x = c then run v x e else if v x < c then run v x l else run v x h

variable [DecidableEq R]

def fixed (z : ℕ) : {n : ℕ} → Test A R n → Finset R
  | _, stop r => {r}
  | _, bit _ l h => fixed z l ∪ fixed z h
  | _, level c l h e =>
    if z = c then fixed z e else if z < c then fixed z l else fixed z h

def possible : {n : ℕ} → Test A R n → Finset R
  | _, stop r => {r}
  | _, bit _ l h => possible l ∪ possible h
  | _, level c l h e => (possible l ∪ possible h) ∪ fixed c e

theorem contains (v : A → ℕ) (x : A) (q : Test A R p) :
    run v x q ∈ fixed (v x) q ∧ run v x q ∈ possible q := by
  induction q with
  | stop r => simp [run, fixed, possible]
  | bit f l h il ih =>
    simp only [run, fixed, possible, Finset.mem_union]
    split
    · exact ⟨Or.inr ih.1, Or.inr ih.2⟩
    · exact ⟨Or.inl il.1, Or.inl il.2⟩
  | level c l h e il ih ie =>
    by_cases eq : v x = c
    · subst c
      simp only [run, fixed, possible, if_true, Finset.mem_union]
      exact ⟨ie.1, Or.inr ie.1⟩
    · simp only [run, fixed, possible, if_neg eq, Finset.mem_union]
      split
      · exact ⟨il.1, Or.inl (Or.inl il.2)⟩
      · exact ⟨ih.1, Or.inl (Or.inr ih.2)⟩

theorem fixedCount (z : ℕ) (q : Test A R p) : (fixed z q).card ≤ 2^p := by
  induction q with
  | stop r => simp [fixed]
  | bit f l h il ih =>
    rw [fixed, pow_succ]
    exact (Finset.card_union_le _ _).trans (by omega)
  | level c l h e il ih ie =>
    rw [fixed, pow_succ]
    split
    · omega
    · split <;> omega

theorem count (q : Test A R p) : (possible q).card ≤ (p+1)*2^p := by
  induction q with
  | stop r => simp [possible]
  | @bit n f l h il ih =>
    rw [possible]
    apply (Finset.card_union_le _ _).trans
    calc
      _ ≤ (n+1)*2^n + (n+1)*2^n := Nat.add_le_add il ih
      _ = (n+1)*2^(n+1) := by ring
      _ ≤ _ := Nat.mul_le_mul_right _ (by omega)
  | @level n c l h e il ih ie =>
    rw [possible]
    apply (Finset.card_union_le _ _).trans
    calc
      _ ≤ ((n+1)*2^n + (n+1)*2^n) + 2^n :=
        Nat.add_le_add ((Finset.card_union_le _ _).trans (Nat.add_le_add il ih))
          (fixedCount c e)
      _ ≤ ((n+1)*2^n + (n+1)*2^n) + (2^n + 2^n) := Nat.add_le_add_left (Nat.le_add_right _ _) _
      _ = _ := by ring

private theorem many {B C : Type} [DecidableEq C] (s : Finset B)
    (f : B → Finset C) (d : ℕ) (bound : ∀ b, (f b).card ≤ d) :
    (s.biUnion f).card ≤ s.card * d := by
  classical
  induction s using Finset.induction_on with
  | empty => simp
  | @insert b s hb ih =>
    rw [Finset.biUnion_insert, Finset.card_insert_of_not_mem hb, Nat.succ_mul]
    apply (Finset.card_union_le _ _).trans
    have := bound b
    omega

/-- Each output list covers at most d shift pairs, even when a guess
chooses a different tree. A successful list must exist on each pair. -/
theorem lists {W : Type} [Fintype A] [DecidableEq A] [Fintype W]
    (v : A → ℕ) (test : W → Test A R p) (covered : R → Finset A) (d : ℕ)
    (small : ∀ r, (covered r).card ≤ d)
    (success : ∀ x, ∃ w, x ∈ covered (run v x (test w))) :
    Fintype.card A ≤ Fintype.card W * ((p+1) * 2^p * d) := by
  let group (w : W) := (possible (test w)).biUnion covered
  have size (w : W) : (group w).card ≤ (p+1) * 2^p * d :=
    (many _ covered d small).trans (Nat.mul_le_mul_right d (count (test w)))
  have sub : Finset.univ ⊆ Finset.univ.biUnion group := by
    intro x _
    obtain ⟨w, hw⟩ := success x
    exact Finset.mem_biUnion.mpr ⟨w, Finset.mem_univ _,
      Finset.mem_biUnion.mpr ⟨_, (contains v x (test w)).2, hw⟩⟩
  exact (Finset.card_le_card sub).trans (many _ group _ size)

end Test

#print axioms Test.contains
#print axioms Test.fixedCount
#print axioms Test.count
#print axioms Test.lists

end ChargeLists
