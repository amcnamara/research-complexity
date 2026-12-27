import Std

/-!
Reference splicing on a rectangular array of visits. Rows and columns
are indexed from zero through their respective bounds, inclusive.
Donor identities live in α. Each coordinate is observable on every
donor. Distinct donors are separated by each complete list of coordinates.
-/

namespace WindowGrid

variable {α β γ : Type}

/-- Every observation on a line is equal. If it differs from the
reference, no change of donor is possible anywhere on this line. -/
theorem line (r : α) (f : Nat → α) (g : α → β) (k : Nat)
    (link : ∀ j < k, f j = f (j+1) ∨ (g (f j) = g r ∧ g (f (j+1)) = g r)) :
    ∀ j ≤ k, g (f j) = g (f 0) ∧ (g (f 0) ≠ g r → f j = f 0) := by
  intro j
  induction j with
  | zero => exact fun _ => ⟨rfl, fun _ => rfl⟩
  | succ j ih =>
    intro hj
    obtain ⟨val, fixed⟩ := ih (Nat.le_of_succ_le hj)
    rcases link j hj with eq | ⟨left, right⟩
    · exact ⟨(congrArg g eq.symm).trans val, fun h => eq.symm.trans (fixed h)⟩
    · have atRef := val.symm.trans left
      exact ⟨right.trans atRef.symm, fun h => False.elim (h atRef)⟩

/-- All observed row chunks and column symbols belong together on one donor.
The last input advance in a row and the initialization of the blank tape
only add equality requirements and are omitted here. -/
theorem closure (r : α) (d : Nat → Nat → α)
    (bit : α → Nat → β) (code : α → Nat → γ) (n w : Nat)
    (sepBit : ∀ a b, (∀ i ≤ n, bit a i = bit b i) → a = b)
    (sepCode : ∀ a b, (∀ j ≤ w, code a j = code b j) → a = b)
    (hor : ∀ i ≤ n, ∀ j < w, d i j = d i (j+1) ∨
      (bit (d i j) i = bit r i ∧ bit (d i (j+1)) i = bit r i))
    (ver : ∀ j ≤ w, ∀ i < n, d i j = d (i+1) j ∨
      (code (d i j) j = code r j ∧ code (d (i+1) j) j = code r j)) :
    ∃ a, ∀ i ≤ n, ∀ j ≤ w, bit (d i j) i = bit a i ∧ code (d i j) j = code a j := by
  classical
  have row := fun i (hi : i ≤ n) =>
    line r (d i) (fun a => bit a i) w (hor i hi)
  have col := fun j (hj : j ≤ w) =>
    line r (fun i => d i j) (fun a => code a j) n (ver j hj)
  by_cases same : ∀ i ≤ n, bit (d i 0) i = bit r i
  · refine ⟨r, fun i hi j hj => ⟨((row i hi j hj).1.trans (same i hi)), ?_⟩⟩
    apply (col j hj i hi).1.trans
    by_cases he : code (d 0 j) j = code r j
    · exact he
    · have eq : d 0 j = r := by
        apply sepBit
        intro k hk
        rw [← (col j hj k hk).2 he]
        exact (row k hk j hj).1.trans (same k hk)
      exact congrArg (fun a => code a j) eq
  · obtain ⟨i, hi⟩ := Classical.not_forall.mp same
    obtain ⟨hin, diff⟩ := Classical.not_forall.mp hi
    have across : ∀ j ≤ w, d i j = d i 0 := fun j hj => (row i hin j hj).2 diff
    have allCode : ∀ j ≤ w, code (d 0 j) j = code (d i 0) j := by
      intro j hj
      exact (col j hj i hin).1.symm.trans (congrArg (fun a => code a j) (across j hj))
    have change : ¬ ∀ j ≤ w, code (d 0 j) j = code r j := by
      intro hc
      have eq := sepCode (d i 0) r fun j hj => (allCode j hj).symm.trans (hc j hj)
      exact diff (congrArg (fun a => bit a i) eq)
    obtain ⟨j, hj⟩ := Classical.not_forall.mp change
    obtain ⟨hjw, altered⟩ := Classical.not_forall.mp hj
    have down : ∀ k ≤ n, d k j = d i 0 := fun k hk =>
      ((col j hjw k hk).2 altered).trans (((col j hjw i hin).2 altered).symm.trans (across j hjw))
    refine ⟨d i 0, fun k hk l hl => ⟨?_, (col l hl k hk).1.trans (allCode l hl)⟩⟩
    exact (row k hk l hl).1.trans
      ((row k hk j hjw).1.symm.trans (congrArg (fun a => bit a k) (down k hk)))

#print axioms line
#print axioms closure
end WindowGrid
