import Mathlib.Data.List.Nodup
import Mathlib.Data.Nat.Init
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Exact obstruction to a short second batch and locality of stored repairs. -/
namespace GridRounds

/-- Unnormalized Bayes error for a fixed batch of size j.
The two prior weights are a and b. Each reply multiplies the two weights
by (3,1) or (1,3), with a common factor 1/4 suppressed. -/
def loss : ℕ → ℕ → ℕ → ℕ
  | 0, a, b => min a b
  | j+1, a, b => loss j (3*a) b + loss j a (3*b)

theorem keep (j a b : ℕ) : loss j a b ≤ 4^j * b := by
  induction j generalizing a b with
  | zero => simp [loss]
  | succ j ih =>
    rw [loss, pow_succ]
    nlinarith only [ih (3*a) b, ih a (3*b)]

/-- The all-opposing continuation is the obstruction to retaining
the same preferred hypothesis on every branch. -/
theorem keepIff (j a b : ℕ) : loss j a b = 4^j * b ↔ 3^j * b ≤ a := by
  induction j generalizing a b with
  | zero => simp [loss, min_eq_right_iff]
  | succ j ih =>
    rw [loss, pow_succ, pow_succ, mul_assoc (3^j) 3 b]
    constructor
    · intro eqn
      apply (ih a (3*b)).mp
      nlinarith only [eqn, keep j (3*a) b, keep j a (3*b)]
    · intro h
      have h₁ : 3^j * b ≤ 3*a := by nlinarith
      rw [(ih (3*a) b).mpr h₁, (ih a (3*b)).mpr h]
      ring

theorem margin (v j : ℕ) : loss j (3^v) 1 = 4^j ↔ j ≤ v := by
  simpa [Nat.pow_le_pow_iff_right (by decide : 1 < (3 : ℕ))] using keepIff j (3^v) 1

variable {V : Type} (seed : V → Prop) (step : V → V → Prop)

/-- A path is recorded backwards, with the most recent face at the head. -/
def path : List V → Prop
  | [] => False
  | [x] => seed x
  | y :: x :: xs => step x y ∧ path (x :: xs)

private theorem suffixPath {z : V} {xs : List V}
    (walk : path seed step xs) (nd : xs.Nodup) (hz : z ∈ xs) :
    ∃ ys, path seed step (z :: ys) ∧ (z :: ys).Nodup := by
  induction xs with
  | nil => simp at hz
  | cons x xs ih =>
    rcases List.mem_cons.mp hz with h | h
    · subst x
      exact ⟨xs,walk,nd⟩
    · apply ih _ (List.nodup_cons.mp nd).2 h
      cases xs with
      | nil => simp at h
      | cons v vs => exact walk.2

/-- Delete loops during propagation, even when a face can fail again. -/
theorem propagate (bad : ℕ → V → Prop)
    (start : ∀ z, bad 0 z → seed z)
    (next : ∀ t z, bad (t+1) z → bad t z ∨ ∃ x, bad t x ∧ step x z)
    (t : ℕ) (z : V) (hz : bad t z) :
    ∃ ys, path seed step (z :: ys) ∧ (z :: ys).Nodup := by
  induction t generalizing z with
  | zero => exact ⟨[],start z hz,by simp⟩
  | succ t ih =>
    rcases next t z hz with prev | ⟨x,hx,hstep⟩
    · exact ih z prev
    obtain ⟨xs,walk,nd⟩ := ih x hx
    by_cases seen : z ∈ x :: xs
    · exact suffixPath seed step walk nd seen
    · exact ⟨x :: xs,⟨hstep,walk⟩,List.nodup_cons.mpr ⟨seen,nd⟩⟩

/-- A simple path of at least k steps has a simple k-step prefix from its seed. -/
theorem pathPrefix (k : ℕ) {z : V} {xs : List V}
    (walk : path seed step (z :: xs)) (nd : (z :: xs).Nodup) (long : k ≤ xs.length) :
    ∃ x ys, path seed step (x :: ys) ∧ (x :: ys).Nodup ∧ ys.length = k := by
  induction xs generalizing z with
  | nil => exact ⟨z,[],walk,nd,by symm; simpa using long⟩
  | cons x xs ih =>
    by_cases e : (x :: xs).length = k
    · exact ⟨z,x :: xs,walk,nd,e⟩
    · apply ih (z := x) walk.2 (List.nodup_cons.mp nd).2
      simp only [List.length_cons] at long e
      omega


/-- Running out of replies forces a simple path of k initial errors.
Here 'ready' may also include faces outside the prescribed neighborhood. -/
theorem missing (k : ℕ) (ready : V → Prop)
    (covers : ∀ x xs, path seed step (x :: xs) → xs.length < k → ready x)
    (bad : ℕ → V → Prop)
    (start : ∀ z, bad 0 z → seed z)
    (next : ∀ t z, bad (t+1) z → bad t z ∨ ∃ x, bad t x ∧ step x z)
    (t : ℕ) (z : V) (hz : bad t z) (absent : ¬ ready z) :
    ∃ x ys, path seed step (x :: ys) ∧ (x :: ys).Nodup ∧ ys.length = k := by
  obtain ⟨xs,h,nd⟩ := propagate seed step bad start next t z hz
  have long : k ≤ xs.length := Nat.le_of_not_gt fun short => absent (covers z xs h short)
  exact pathPrefix seed step k h nd long

#print axioms keep
#print axioms keepIff
#print axioms margin
#print axioms propagate
#print axioms pathPrefix
#print axioms missing

end GridRounds
