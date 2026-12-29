import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.Basic

namespace VaryingReads
open Finset

variable {q : ℕ}

local instance : WellFoundedLT (Fin q) := ⟨(measure (fun i : Fin q => i.val)).wf⟩

/-- The inputs to the NOTs on the mixed mask Y and on the upper mask W.
    The splice proves the required highs on Y with the word from W supplied.
    Only bits used upstream of another NOT need zero certificates. -/
theorem mixed
    (up : Fin q → Prop) (word actual : Fin q → Prop)
    (small large : Fin q → (Fin q → Prop) → Prop)
    (main : (Fin q → Prop) → Prop)
    (support : ∀ i a b, (∀ j, j < i → up j → (a j ↔ b j)) →
      (small i a ↔ small i b))
    (below : ∀ i, small i word → large i word)
    (onW : ∀ i, word i ↔ ¬ large i word)
    (onY : ∀ i, actual i ↔ ¬ small i actual)
    (proofs : ∀ i, up i → ¬ word i → small i word)
    (mono : ∀ a b, (∀ i, a i → b i) → main a → main b)
    (accept : main word) :
    (∀ i, up i → (word i ↔ actual i)) ∧ main actual := by
  have step (i : Fin q) (ih : ∀ j, j < i → up j → (word j ↔ actual j)) :
      (word i → actual i) ∧ (up i → (actual i → word i)) := by
    have agree := support i word actual ih
    constructor
    · intro h
      exact (onY i).mpr fun hi => (onW i).mp h (below i (agree.mpr hi))
    · intro hu ha
      by_contra hz
      exact (onY i).mp ha (agree.mp (proofs i hu hz))
  have same (i : Fin q) : up i → (word i ↔ actual i) := by
    induction i using WellFoundedLT.induction with
    | ind i ih =>
      intro hu
      exact ⟨(step i ih).1, (step i ih).2 hu⟩
  exact ⟨same, mono word actual (fun i => (step i (fun j _ => same j)).1) accept⟩

/-- Both donors retain their past doubles. Their sets of touched copies agree.
    The current changes take place in just one additional copy. -/
theorem budget {Leaf Copy : Type} [DecidableEq Leaf] [DecidableEq Copy]
    (a b fresh : Finset Leaf) (atCopy : Leaf → Copy) (c : Copy)
    (d k j : ℕ) (ha : a.card ≤ d) (hb : b.card ≤ d) (hf : fresh.card ≤ 6 * k)
    (past : a.image atCopy = b.image atCopy)
    (num : (a.image atCopy).card ≤ j) (one : ∀ x ∈ fresh, atCopy x = c) :
    (a ∪ b ∪ fresh).card ≤ 2 * d + 6 * k ∧
    ((a ∪ b ∪ fresh).image atCopy).card ≤ j + 1 := by
  constructor
  · have h₁ := card_union_le a b
    have h₂ := card_union_le (a ∪ b) fresh
    omega
  · have sub : (a ∪ b ∪ fresh).image atCopy ⊆ insert c (a.image atCopy) := by
      intro z hz
      obtain ⟨x, hx, rfl⟩ := mem_image.mp hz
      rcases mem_union.mp hx with hab | hnew
      · apply mem_insert_of_mem
        rcases mem_union.mp hab with h | h
        · exact mem_image_of_mem _ h
        · rw [past]
          exact mem_image_of_mem _ h
      · rw [one x hnew]
        exact mem_insert_self _ _
    have h₁ := card_le_card sub
    have h₂ := card_insert_le c (a.image atCopy)
    omega

def fall (b : ℕ → Bool) (s : ℕ) : ℕ :=
  if b s = true ∧ b (s+1) = false then 1 else 0

def rise (b : ℕ → Bool) (s : ℕ) : ℕ :=
  if b s = false ∧ b (s+1) = true then 1 else 0

theorem falls (b : ℕ → Bool) (n : ℕ) :
    ∑ s ∈ range n, fall b s ≤ 1 + ∑ s ∈ range n, rise b s := by
  have balance (t : ℕ) : (∑ s ∈ range t, fall b s) + (b t).toNat =
      (b 0).toNat + ∑ s ∈ range t, rise b s := by
    induction t with
    | zero => simp
    | succ t ih =>
      rw [sum_range_succ, sum_range_succ]
      have h : fall b t + (b (t+1)).toNat = (b t).toNat + rise b t := by
        cases h₁ : b t <;> cases h₂ : b (t+1) <;> simp [fall, rise, h₁, h₂]
      omega
  have h₀ : (b 0).toNat ≤ 1 := by cases b 0 <;> decide
  have h := balance n
  omega

/-- Work on a chain compressed to one strict change per step. A rise
    requires a simultaneous predecessor drop by positivity of the NOT input.
    The recursion counts directed paths, including singleton paths. -/
theorem pathBound (n : ℕ) (w : Fin q → ℕ → Bool)
    (pred : Fin q → Finset (Fin q)) (p : Fin q → ℕ)
    (earlier : ∀ i j, j ∈ pred i → j < i)
    (paths : ∀ i, p i = 1 + ∑ j ∈ pred i, p j)
    (change : ∀ s < n, ∃ i, w i s ≠ w i (s+1))
    (cause : ∀ s < n, ∀ i, w i s = false → w i (s+1) = true →
      ∃ j ∈ pred i, w j s = true ∧ w j (s+1) = false) :
    n ≤ ∑ i, p i := by
  have one (s : ℕ) (hs : s ∈ range n) : 1 ≤ ∑ i, fall (w i) s := by
    obtain ⟨i, hi⟩ := change s (mem_range.mp hs)
    have existsDrop : ∃ j, fall (w j) s = 1 := by
      cases h₁ : w i s <;> cases h₂ : w i (s+1)
      · exact (hi (h₁.trans h₂.symm)).elim
      · obtain ⟨j, _, ha, hb⟩ := cause s (mem_range.mp hs) i h₁ h₂
        exact ⟨j, by simp [fall, ha, hb]⟩
      · exact ⟨i, by simp [fall, h₁, h₂]⟩
      · exact (hi (h₁.trans h₂.symm)).elim
    obtain ⟨j, hj⟩ := existsDrop
    exact hj ▸ single_le_sum (f := fun i => fall (w i) s)
      (fun _ _ => Nat.zero_le _) (mem_univ j)
  have bound (i : Fin q) : ∑ s ∈ range n, fall (w i) s ≤ p i := by
    induction i using WellFoundedLT.induction with
    | ind i ih =>
      have riseCost (s : ℕ) (hs : s ∈ range n) :
          rise (w i) s ≤ ∑ j ∈ pred i, fall (w j) s := by
        unfold rise
        split
        · next h =>
          obtain ⟨j, hj, ha, hb⟩ := cause s (mem_range.mp hs) i h.1 h.2
          have e : fall (w j) s = 1 := by simp [fall, ha, hb]
          exact e ▸ single_le_sum (f := fun j => fall (w j) s)
            (fun _ _ => Nat.zero_le _) hj
        · exact Nat.zero_le _
      have hr := sum_le_sum riseCost
      rw [sum_comm] at hr
      rw [paths i]
      exact (falls (w i) n).trans (Nat.add_le_add_left
        (hr.trans (sum_le_sum (fun j hj => ih j (earlier i j hj)))) 1)
  have total := sum_le_sum one
  rw [sum_comm] at total
  simpa using total.trans (sum_le_sum (fun i _ => bound i))

#print axioms mixed
#print axioms budget
#print axioms falls
#print axioms pathBound

end VaryingReads
