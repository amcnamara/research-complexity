import Std

namespace CountSlices

/-- Number at indices strictly below n. -/
def before (f : Nat → Nat) : Nat → Nat
  | 0 => 0
  | n+1 => before f n + f n

def through (f : Nat → Nat) (n : Nat) := before f (n+1)

structure Image (f g F : Nat → Nat) : Prop where
  strict : ∀ {i j}, i < j → F i < F j
  onImage : ∀ i, g (F i) = f i
  outside : ∀ n, (∀ i, n ≠ F i) → g n = 0

variable {f g F : Nat → Nat}

private theorem gap (g : Nat → Nat) {a b : Nat} (h : a ≤ b)
    (zero : ∀ n, a ≤ n → n < b → g n = 0) : before g b = before g a := by
  induction h with
  | refl => rfl
  | @step b hb ih =>
    rw [before, zero b hb (by omega), Nat.add_zero]
    exact ih (fun n hn lt => zero n hn (by omega))

theorem count_below (h : Image f g F) (t : Nat) :
    before g (F t) = before f t := by
  induction t with
  | zero =>
    apply gap g (Nat.zero_le _)
    intro n _ lt
    apply h.outside
    intro i
    cases i with
    | zero => omega
    | succ i => have := h.strict (show 0 < i+1 by omega); omega
  | succ t ih =>
    have between : before g (F (t+1)) = before g (F t+1) := by
      apply gap g (h.strict (Nat.lt_succ_self t))
      intro n lower upper
      change n < F (t+1) at upper
      apply h.outside
      intro i
      by_cases l : i < t
      · have := h.strict l
        omega
      by_cases r : t+1 < i
      · have := h.strict r
        omega
      have : i = t ∨ i = t+1 := by omega
      rcases this with rfl | rfl <;> omega
    rw [between, before, before, ih, h.onImage]

theorem inclusive (h : Image f g F) (t : Nat) :
    through g (F t) = through f t := by
  rw [through, through, before, before, count_below h, h.onImage]

theorem difference (f : Nat → Nat) (t : Nat) : through f t - before f t = f t := by
  rw [through, before]
  omega

theorem slice_unique (h : Image f g F) :
    (∀ t, f t ≤ 1) ↔ (∀ n, g n ≤ 1) := by
  constructor
  · intro small n
    by_cases e : ∃ t, n = F t
    · obtain ⟨t, rfl⟩ := e
      rw [h.onImage]
      exact small t
    · rw [h.outside n (fun t eq => e ⟨t, eq⟩)]
      omega
  · intro small t
    rw [← h.onImage]
    exact small _

private theorem monotone (g : Nat → Nat) {a b : Nat} (h : a ≤ b) :
    before g a ≤ before g b := by
  induction h with
  | refl => omega
  | step _ ih => rw [before]; omega

theorem inclusive_unique (h : Image f g F) :
    (∀ t, through f t ≤ 1) ↔ (∀ n, through g n ≤ 1) := by
  constructor
  · intro small n
    have dom : n ≤ F n := by
      induction n with
      | zero => omega
      | succ n ih =>
        exact Nat.le_trans (Nat.succ_le_succ ih) (h.strict (Nat.lt_succ_self n))
    apply Nat.le_trans (monotone g (Nat.succ_le_succ dom))
    change through g (F n) ≤ 1
    rw [inclusive h]
    exact small n
  · intro small t
    rw [← inclusive h]
    exact small _

#print axioms count_below
#print axioms inclusive
#print axioms difference
#print axioms slice_unique
#print axioms inclusive_unique
end CountSlices
