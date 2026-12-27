import Std

/-! Coin-independent replacement laws and adaptive selections.
    Lists count multiplicities. Nonnegative integer weights allow the
    replacement lists to have a common denominator without duplicating words.
    The per-word hypothesis concerns each list entry across all schedules. -/

namespace TapeError

variable {R M X : Type}

def total (xs : List X) (f : X → Nat) : Nat :=
  match xs with
  | [] => 0
  | x :: tail => f x + total tail f

theorem total_add (xs : List X) (f g : X → Nat) :
    total xs (fun x => f x + g x) = total xs f + total xs g := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    simp only [total, ih]
    omega

theorem total_swap (rs : List R) (xs : List X) (f : R → X → Nat) :
    total rs (fun r => total xs (f r)) =
    total xs (fun x => total rs (fun r => f r x)) := by
  induction rs with
  | nil =>
    change 0 = total xs (fun _ => 0)
    induction xs with
    | nil => rfl
    | cons x xs ih => rw [total, Nat.zero_add]; exact ih
  | cons r rs ih =>
    simp only [total]
    rw [total_add, ih]

theorem total_mono (xs : List X) (f g : X → Nat)
    (h : ∀ x ∈ xs, f x ≤ g x) : total xs f ≤ total xs g := by
  induction xs with
  | nil => exact Nat.le_refl 0
  | cons x xs ih =>
    exact Nat.add_le_add (h x (by simp))
      (ih fun y hy => h y (List.mem_cons_of_mem _ hy))

theorem total_one (xs : List X) (f : X → Nat) (x : X)
    (h : x ∈ xs) : f x ≤ total xs f := by
  induction xs with
  | nil => simp at h
  | cons a xs ih =>
    rw [total]
    rcases List.mem_cons.mp h with h | h
    · subst a
      omega
    · have ht := ih h
      omega

theorem total_const (xs : List X) (a : Nat) :
    total xs (fun _ => a) = xs.length * a := by
  induction xs with
  | nil => simp [total]
  | cons x xs ih =>
    simp only [total, ih, List.length_cons, Nat.succ_mul]
    omega

theorem total_mul (xs : List X) (f : X → Nat) (a : Nat) :
    total xs (fun x => f x * a) = total xs f * a := by
  induction xs with
  | nil => simp [total]
  | cons x xs ih => simp only [total, ih, Nat.add_mul]

theorem mul_total (xs : List X) (f : X → Nat) (a : Nat) :
    total xs (fun x => a * f x) = a * total xs f := by
  induction xs with
  | nil => simp [total]
  | cons x xs ih => simp only [total, ih, Nat.mul_add]

/-- Each schedule can choose its own mask, but the library and all weights
    are fixed before the schedule. A hit counts only a false acceptance.
    Score may be zero on an exceptional schedule. -/
theorem transfer (rs : List R) (ms : List M) (xs : M → List X)
    (wt : M → X → Nat) (hit : R → X → Nat) (score : R → Nat) (D E : Nat)
    (budget : ∀ m ∈ ms, total (xs m) (wt m) ≤ D)
    (fixedWord : ∀ m ∈ ms, ∀ x ∈ xs m, total rs (fun r => hit r x) ≤ E)
    (row : ∀ r ∈ rs, score r = 0 ∨ ∃ m ∈ ms,
      score r ≤ total (xs m) (fun x => wt m x * hit r x)) :
    total rs score ≤ ms.length * (D * E) := by
  let mass := fun (r : R) (m : M) => total (xs m) (fun x => wt m x * hit r x)
  calc
    total rs score ≤ total rs (fun r => total ms (mass r)) := by
      apply total_mono
      intro r hr
      rcases row r hr with hz | ⟨m, hm, h⟩
      · exact hz ▸ Nat.zero_le _
      · exact Nat.le_trans h (total_one ms (mass r) m hm)
    _ = total ms (fun m => total rs (fun r => mass r m)) := total_swap rs ms mass
    _ ≤ total ms (fun _ => D * E) := by
      apply total_mono
      intro m hm
      dsimp only [mass]
      rw [total_swap]
      calc
        _ ≤ total (xs m) (fun x => wt m x * E) := by
          apply total_mono
          intro x hx
          rw [mul_total]
          exact Nat.mul_le_mul_left _ (fixedWord m hm x hx)
        _ = total (xs m) (wt m) * E := total_mul _ _ _
        _ ≤ D * E := Nat.mul_le_mul_right E (budget m hm)
    _ = ms.length * (D * E) := total_const _ _

/-- A fixed list containing one accepted false word for every schedule
    already needs at least the schedule count divided by the error count. -/
theorem cover (rs : List R) (xs : List X) (hit : R → X → Nat) (E : Nat)
    (fixedWord : ∀ x ∈ xs, total rs (fun r => hit r x) ≤ E)
    (row : ∀ r ∈ rs, ∃ x ∈ xs, 1 ≤ hit r x) :
    rs.length ≤ xs.length * E := by
  calc
    rs.length = total rs (fun _ => 1) := by rw [total_const, Nat.mul_one]
    _ ≤ total rs (fun r => total xs (hit r)) := by
      apply total_mono
      intro r hr
      obtain ⟨x, hx, h⟩ := row r hr
      exact Nat.le_trans h (total_one xs (hit r) x hx)
    _ = total xs (fun x => total rs (fun r => hit r x)) := total_swap rs xs hit
    _ ≤ total xs (fun _ => E) := total_mono _ _ _ fixedWord
    _ = xs.length * E := total_const _ _

#print axioms transfer
#print axioms cover

end TapeError

namespace TapeError.Tiny

-- A separate two-bit control. A word is two copies of a vector.
-- The record is evaluation of its degree-one polynomial in the binary field.
abbrev V := Bool × Bool

def record (r : Bool) (u : V) : Bool := u.1 ^^ (u.2 && r)

def partner (r : Bool) (u : V) : V := (u.1 ^^ r, !u.2)

def hit (r : Bool) (u v : V) : Nat :=
  if record r u = record r v then 1 else 0

theorem adaptive : ∀ (r : Bool) (u : V),
    partner r (partner r u) = u ∧ partner r u ≠ u ∧
    record r (partner r u) = record r u ∧ hit r u (partner r u) = 1 := by
  intro r u
  obtain ⟨a, b⟩ := u
  cases r <;> cases a <;> cases b <;> decide

theorem fixed : ∀ (u v : V), u ≠ v → total [false, true] (fun r => hit r u v) ≤ 1 := by
  intro u v
  obtain ⟨a, b⟩ := u
  obtain ⟨c, d⟩ := v
  cases a <;> cases b <;> cases c <;> cases d <;> decide

#print axioms adaptive
#print axioms fixed

end TapeError.Tiny
