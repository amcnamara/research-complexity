import Std

/- The matching lemma after splitting an alternating traversal, and the
   side schedule of the accepted scan. True is front, false is rear. -/
namespace Matching

def close (g : Nat) : List Nat → Prop
  | [] | [_] => True
  | x :: y :: ys => x < y ∧ y ≤ x+g ∧ close g (y :: ys)

theorem sorted (g : Nat) (l : List Nat) (h : close g l) :
    l.Pairwise (· < ·) := by
  induction l with
  | nil => simp
  | cons i l ih =>
    cases l with
    | nil => simp
    | cons j js =>
      have hj : i < j ∧ j ≤ i+g ∧ close g (j::js) := h
      have later := ih hj.2.2
      refine List.pairwise_cons.mpr ⟨?_, later⟩
      intro a ha
      rcases List.mem_cons.mp ha with rfl | hmem
      · exact hj.1
      · exact Nat.lt_trans hj.1 ((List.pairwise_cons.mp later).1 _ hmem)

def positions (n : Nat) (side : Nat → Bool) (b : Bool) :=
  (List.range n).filter fun i => side i == b

theorem fixed (n g : Nat) (side : Nat → Bool) (b : Bool) (xs : List Nat)
    (covers : xs.Perm (positions n side b)) (step : close g xs) :
    xs = positions n side b := by
  apply List.Perm.eq_of_sorted (le := (· < ·)) _ (sorted g xs step) _ covers
  · intro a b' _ _ h k
    omega
  · exact List.Pairwise.filter _ List.pairwise_lt_range

-- The pairs have equal symbols. Each arm is a permutation of exactly
-- the corresponding first-order positions. Two steps in the second
-- traversal yield one step in each arm.
theorem pairing_iff {B : Type} (n g : Nat) (side : Nat → Bool) (code : Nat → B) :
    (∃ f r : List Nat, f.Perm (positions n side true) ∧
      r.Perm (positions n side false) ∧ close g f ∧ close g r ∧ f.map code = r.map code) ↔
    (close g (positions n side true) ∧ close g (positions n side false) ∧
      (positions n side true).map code = (positions n side false).map code) := by
  constructor
  · rintro ⟨f, r, fp, rp, fc, rc, he⟩
    rw [← fixed n g side true f fp fc, ← fixed n g side false r rp rc]
    exact ⟨fc, rc, he⟩
  · intro h
    exact ⟨_, _, List.Perm.refl _, List.Perm.refl _, h⟩

def pairs : Nat → List Bool
  | 0 => []
  | n+1 => true :: false :: pairs n

def scan : Nat → List Bool
  | 0 => [true, true]
  | t+1 => scan t ++ (true :: (pairs (2*t+2) ++ [true]))

def trace (t : Nat) := scan t ++ List.replicate (2*t+2) false

theorem pair_counts (n : Nat) :
    (pairs n).count true = n ∧ (pairs n).count false = n := by
  induction n with
  | zero => decide
  | succ n ih => simp [pairs, List.count_cons, ih.1, ih.2]

theorem scan_counts (t : Nat) :
    (scan t).count true = (t+1)*(t+2) ∧ (scan t).count false = t*(t+1) := by
  induction t with
  | zero => decide
  | succ t ih =>
    rw [scan]
    have hp := pair_counts (2*t+2)
    simp [List.count_cons, hp.1, hp.2, ih.1, ih.2]
    all_goals simp [Nat.add_mul, Nat.mul_add] <;> omega

theorem counts (t : Nat) :
    (trace t).count true = (t+1)*(t+2) ∧
    (trace t).count false = (t+1)*(t+2) ∧ (trace t).length = 2*((t+1)*(t+2)) := by
  have hr : ∀ l : List Bool, l.length = l.count true + l.count false := by
    intro l
    induction l with
    | nil => decide
    | cons b xs ih =>
      cases b <;> simp [List.count_cons, ih] <;> omega
  rw [hr (trace t)]
  have hs := scan_counts t
  simp [trace, hs.1, hs.2, List.count_replicate]
  all_goals simp [Nat.add_mul, Nat.mul_add] <;> omega

-- Just before the next position, the counter for a side is the distance
-- from its latest occurrence. Zero means that side has not appeared yet.
-- Only check a counter upon seeing its own side again.
def age (c : Nat) := if c = 0 then 0 else c+1

def gaps : List Bool → Nat → Nat → Prop
  | [], _, _ => True
  | true :: xs, f, r => f ≤ 4 ∧ gaps xs 1 (age r)
  | false :: xs, f, r => r ≤ 4 ∧ gaps xs (age f) 1

theorem pairs_pass (n f r : Nat) (tail : List Bool) (hf : f ≤ 4) (hr : r ≤ 3)
    (ht : gaps tail 2 1) : gaps (pairs (n+1) ++ tail) f r := by
  induction n generalizing f r with
  | zero =>
    have h : age r ≤ 4 := by unfold age; split <;> omega
    exact ⟨hf, h, ht⟩
  | succ n ih =>
    have h : age r ≤ 4 := by unfold age; split <;> omega
    exact ⟨hf, h, ih 2 1 (by decide) (by decide)⟩

theorem scan_pass (t : Nat) (tail : List Bool)
    (ht : ∀ r, r ≤ 2 → gaps tail 1 r) : gaps (scan t ++ tail) 0 0 := by
  induction t generalizing tail with
  | zero => exact ⟨by decide, by decide, ht 0 (by decide)⟩
  | succ t ih =>
    rw [scan, List.append_assoc]
    apply ih
    intro r hr
    have h : age r ≤ 3 := by unfold age; split <;> omega
    simp only [List.cons_append, List.append_assoc]
    refine ⟨by decide, ?_⟩
    exact pairs_pass (2*t+1) 1 (age r) (true :: tail) (by decide) h
      ⟨by decide, ht 2 (by decide)⟩

theorem drain (n f r : Nat) (hr : r ≤ 4) : gaps (List.replicate n false) f r := by
  induction n generalizing f r with
  | zero => trivial
  | succ n ih =>
    rw [List.replicate_succ]
    exact ⟨hr, ih _ _ (by decide)⟩

theorem four (t : Nat) : gaps (trace t) 0 0 := by
  apply scan_pass
  intro r hr
  exact drain _ _ r (by omega)

-- Tie the counter recurrence to the distances in actual filtered position lists.
def waiting (i d : Nat) : List Nat → Prop
  | [] => True
  | x :: xs => i ≤ x ∧ (d = 0 ∨ x+d ≤ i+4) ∧ close 4 (x::xs)

theorem miss {i d : Nat} {xs : List Nat} (h : waiting (i+1) (age d) xs) :
    waiting i d xs := by
  cases xs with
  | nil => trivial
  | cons a l =>
    simp only [waiting, age] at h ⊢
    refine ⟨by omega, ?_, h.2.2⟩
    split at h <;> omega

theorem hit {i d : Nat} {xs : List Nat} (h : waiting (i+1) 1 xs) (hd : d ≤ 4) :
    waiting i d (i::xs) := by
  refine ⟨Nat.le_refl i, Or.inr (by omega), ?_⟩
  cases xs with
  | nil => trivial
  | cons x xs =>
    simp only [waiting] at h
    exact ⟨by omega, by omega, h.2.2⟩

def slots (side : Nat → Bool) (i n : Nat) (b : Bool) :=
  (List.range' i n).filter fun j => side j == b

theorem from_gaps (l : List Bool) (i f r : Nat) (side : Nat → Bool)
    (tag : ∀ j, side (i+j) = l[j]?.getD false) (h : gaps l f r) :
    waiting i f (slots side i l.length true) ∧ waiting i r (slots side i l.length false) := by
  induction l generalizing i f r with
  | nil => exact ⟨True.intro, True.intro⟩
  | cons b l ih =>
    have head : side i = b := by simpa using tag 0
    have tail : ∀ j, side (i+1+j) = l[j]?.getD false := by
      intro j
      rw [show i+1+j = i+(j+1) by omega, tag, List.getElem?_cons_succ]
    cases b
    · have h' := ih (i+1) (age f) 1 tail h.2
      simp only [slots, List.length_cons, List.range'_succ, List.filter_cons, head]
      exact ⟨miss h'.1, hit h'.2 h.1⟩
    · have h' := ih (i+1) 1 (age r) tail h.2
      simp only [slots, List.length_cons, List.range'_succ, List.filter_cons, head]
      exact ⟨hit h'.1 h.1, miss h'.2⟩

theorem scheduled (t : Nat) (b : Bool) :
    close 4 (positions (trace t).length (fun i => (trace t)[i]?.getD false) b) := by
  have h := from_gaps (trace t) 0 0 0 (fun i => (trace t)[i]?.getD false)
    (by intro j; simp) (four t)
  have aux (js : List Nat) (hc : waiting 0 0 js) : close 4 js := by
    cases js with
    | nil => trivial
    | cons j js => exact hc.2.2
  unfold positions
  rw [List.range_eq_range']
  apply aux
  cases b
  · exact h.2
  · exact h.1

#print axioms scheduled
#print axioms pairing_iff
#print axioms counts
#print axioms four
end Matching
