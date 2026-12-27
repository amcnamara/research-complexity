import Std

/- A validated column marker is a member of Fin r. The high digit is
   the cycle count in finite control. Digit order is least significant first.
   This file proves the length of one group conditional on those local tests. -/
namespace InterleavedCounter

inductive Frame (r c : Nat) : Nat → Type
  | cycle : Fin c → Frame r c 0
  | put {k} : Fin r → Frame r c k → Frame r c (k+1)

variable {r c k : Nat}

def first : {k : Nat} → Frame r c k → Prop
  | 0, .cycle j => j.val = 0
  | _+1, .put i a => i.val = 0 ∧ first a

def last : {k : Nat} → Frame r c k → Prop
  | 0, .cycle j => j.val + 1 = c
  | _+1, .put i a => i.val + 1 = r ∧ last a

def follows : {k : Nat} → Frame r c k → Frame r c k → Prop
  | 0, .cycle j, .cycle l => j.val + 1 = l.val
  | _+1, .put i a, .put j b =>
    (i.val + 1 = j.val ∧ a = b) ∨ (i.val + 1 = r ∧ j.val = 0 ∧ follows a b)

def rank : {k : Nat} → Frame r c k → Nat
  | 0, .cycle j => j.val
  | _+1, .put i a => i.val + r * rank a

private theorem capacity (r c k : Nat) :
    c * r^(k+1) = r * (c * r^k) := by
  rw [Nat.pow_succ, ← Nat.mul_assoc, Nat.mul_comm _ r]

private theorem bound (x : Frame r c k) : rank x < c * r^k := by
  induction x with
  | cycle j => simp [rank]
  | @put k i a ih =>
    rw [rank, capacity]
    apply Nat.lt_of_lt_of_le _ (Nat.mul_le_mul_left r (Nat.succ_le_of_lt ih))
    rw [Nat.mul_succ]
    omega

private theorem start_rank (x : Frame r c k) (h : first x) : rank x = 0 := by
  induction x with
  | cycle j => exact h
  | put i a ih =>
    rw [first] at h
    simp [rank, h.1, ih h.2]

private theorem end_rank (x : Frame r c k) (h : last x) : rank x + 1 = c * r^k := by
  induction x with
  | cycle j => simpa [rank] using (show j.val + 1 = c from h)
  | put i a ih =>
    rw [last] at h
    rw [rank, capacity, ← ih h.2, Nat.mul_succ]
    omega

theorem carry (x y : Frame r c k) (h : follows x y) : rank x + 1 = rank y := by
  induction x with
  | cycle j => cases y; exact h
  | put i a ih =>
    cases y with
    | put j b =>
      rw [follows] at h
      rw [rank, rank]
      rcases h with ⟨hi, rfl⟩ | ⟨hi, hj, hs⟩
      · omega
      · rw [← ih b hs, Nat.mul_succ]
        omega

private theorem advance (x : Frame r c k) (h : ¬ last x) :
    ∃ y, follows x y := by
  induction x with
  | cycle j =>
    rw [last] at h
    exact ⟨.cycle ⟨j.val+1, by omega⟩, by simp [follows]⟩
  | put i a ih =>
    rw [last] at h
    by_cases hi : i.val+1 = r
    · obtain ⟨b,hb⟩ := ih (fun hl => h ⟨hi,hl⟩)
      refine ⟨.put ⟨0, by omega⟩ b, ?_⟩
      rw [follows]
      exact Or.inr ⟨hi,rfl,hb⟩
    · refine ⟨.put ⟨i.val+1, by omega⟩ a, ?_⟩
      rw [follows]
      exact Or.inl ⟨rfl,rfl⟩

inductive Finish : Frame r c k → Nat → Prop
  | stop {x} : last x → Finish x 1
  | step {x y n} : follows x y → Finish y n → Finish x (n+1)

private theorem remaining {x : Frame r c k} {n : Nat} (h : Finish x n) :
    rank x + n = c * r^k := by
  induction h with
  | stop h => exact end_rank _ h
  | step h _ ih =>
    have := carry _ _ h
    omega

private def isLast : {k : Nat} → (x : Frame r c k) → Decidable (last x)
  | 0, .cycle j => by rw [last]; infer_instance
  | _+1, .put i a => by
    rw [last]
    letI := isLast a
    infer_instance

private theorem realize (n : Nat) (x : Frame r c k) (h : rank x + n = c * r^k) :
    Finish x n := by
  induction n generalizing x with
  | zero => exact False.elim (Nat.ne_of_lt (bound x) h)
  | succ n ih =>
    cases isLast x with
    | isTrue hx =>
      have hn : n = 0 := Nat.succ.inj (Nat.add_left_cancel (h.trans (end_rank x hx).symm))
      subst n
      exact .stop hx
    | isFalse hx =>
      obtain ⟨y,hy⟩ := advance x hx
      apply Finish.step hy
      apply ih
      rw [← carry x y hy, Nat.add_assoc, Nat.add_comm 1]
      exact h

theorem exact_copies (hr : 0 < r) (hc : 0 < c) (k n : Nat) :
    (∃ x : Frame r c k, first x ∧ Finish x n) ↔ n = c * r^k := by
  have start : ∃ x : Frame r c k, first x := by
    induction k with
    | zero => exact ⟨.cycle ⟨0,hc⟩,rfl⟩
    | succ k ih =>
      obtain ⟨a,ha⟩ := ih
      exact ⟨.put ⟨0,hr⟩ a,⟨rfl,ha⟩⟩
  constructor
  · rintro ⟨x,hx,hs⟩
    simpa [start_rank x hx] using remaining hs
  · intro h
    obtain ⟨x,hx⟩ := start
    exact ⟨x,hx,realize n x (by simp [start_rank x hx, h])⟩

#print axioms carry
#print axioms exact_copies
end InterleavedCounter
