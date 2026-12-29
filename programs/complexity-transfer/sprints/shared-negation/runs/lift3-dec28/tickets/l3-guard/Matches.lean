import Mathlib.Tactic.Linarith

namespace MatchedDescent

def Separates {X : Type} (R D : X → Prop) (f : X → Bool) :=
  (∀ x, R x → f x = true) ∧ (∀ x, D x → f x = false)

-- b is the maximum negative and c the maximum matched negative (or zero).
-- The current interval begins at lo and contains the top transcript t.
-- The two cuts include neither the near-top OR nor any assumption below lo
-- on positives. A matched negative here is always internal.
theorem exitOrMatch {X : Type} (R D M : X → Prop) (p : X → ℕ)
    (lo t h b c : ℕ) (hit base guarded : X → Bool)
    (near : ∀ x, R x → t < p x + h → hit x = true)
    (noHit : ∀ x, D x → hit x = false)
    (baseYes : ∀ x, R x → b ≤ p x → base x = true)
    (baseNo : ∀ x, D x → base x = false)
    (guardYes : ∀ x, R x → lo ≤ p x → (M x → c ≤ p x) → guarded x = true)
    (guardNo : ∀ x, D x → guarded x = false)
    (le : c ≤ b) (attain : 0 < c → ∃ y, D y ∧ M y ∧ p y = c)
    (hardBase : ¬ Separates R D (fun x => hit x || base x))
    (hardGuard : ¬ Separates R D (fun x => hit x || guarded x)) :
    ∃ x, R x ∧ p x + h ≤ t ∧ p x < b ∧
      (p x < lo ∨ (lo ≤ p x ∧ M x ∧ ∃ y, D y ∧ M y ∧ p x < p y)) := by
  classical
  by_contra none
  have escape (x : X) (r : R x) (far : p x + h ≤ t) (lt : p x < b) : lo ≤ p x :=
    le_of_not_gt fun e => none ⟨x, r, far, lt, Or.inl e⟩
  have first : lo < b := by
    by_contra short
    apply hardBase
    constructor
    · intro x r
      by_cases a : t < p x + h
      · simp [near x r a]
      · have high : b ≤ p x := le_of_not_gt fun low =>
          short (lt_of_le_of_lt (escape x r (le_of_not_gt a) low) low)
        simp [baseYes x r high]
    · intro x d
      simp [noHit x d, baseNo x d]
  apply hardGuard
  constructor
  · intro x r
    by_cases a : t < p x + h
    · simp [near x r a]
    have inside : lo ≤ p x := by
      by_cases e : p x < b
      · exact escape x r (le_of_not_gt a) e
      · omega
    have safe : M x → c ≤ p x := by
      intro mx
      by_contra low
      obtain ⟨y, d, my, eq⟩ := attain (by omega)
      exact none ⟨x, r, by omega, by omega,
        Or.inr ⟨inside, mx, y, d, my, by omega⟩⟩
    simp [guardYes x r inside safe]
  · intro x d
    simp [noHit x d, guardNo x d]

-- Two comparable evaluations of fixed monotone rails, both matching.
theorem rails (x y : Bool) (a : x ≤ y) (b : (!x) ≤ (!y)) : x = y := by
  cases x <;> cases y <;> first | rfl | contradiction

-- The special entry state of an interval has one more unit of potential
-- than any matched state. The suffix is in [0,B) and decreases by h
-- between matched states of the same interval.
def weight (bound h i v : ℕ) (matched : Bool) :=
  i * (2 + bound/h) + (if matched then 1 + v/h else 2 + bound/h)

theorem capacity (m r bound h : ℕ) (pos : 0 < h)
    (i v : ℕ → ℕ) (matched : ℕ → Bool)
    (start : i 0 < r)
    (small : ∀ a ≤ m, v a ≤ bound)
    (step : ∀ a < m, i (a+1) < i a ∨
        (i (a+1) = i a ∧ matched (a+1) = true ∧
          (matched a = true → v (a+1) + h ≤ v a))) :
    m + 1 ≤ r * (2 + bound/h) := by
  let w := fun a => weight bound h (i a) (v a) (matched a)
  have lim (a : ℕ) (ha : a ≤ m) :
      i a * (2 + bound/h) < w a ∧ w a ≤ (i a+1) * (2 + bound/h) := by
    have hl := Nat.div_le_div_right (c := h) (small a ha)
    simp only [w, weight, Nat.add_mul, one_mul]
    constructor
    · apply Nat.lt_add_of_pos_right
      split <;> exact Nat.add_pos_left (by decide) _
    · split <;> omega
  have drop (a : ℕ) (ha : a < m) : w (a+1) < w a := by
    rcases step a ha with lt | ⟨same, now, gap⟩
    · exact lt_of_le_of_lt ((lim (a+1) ha).2.trans
        (Nat.mul_le_mul_right _ lt)) (lim a ha.le).1
    simp only [w, weight, same, now, if_true]
    cases old : matched a with
    | false =>
      have hl := Nat.div_le_div_right (c := h) (small (a+1) ha)
      simp only [Bool.false_eq_true, if_false]
      omega
    | true =>
      have hl := Nat.div_le_div_right (c := h) (gap old)
      rw [Nat.add_div_right _ pos] at hl
      simp only [if_true]
      omega
  have chain (a : ℕ) (ha : a ≤ m) : w a + a ≤ w 0 := by
    induction a with
    | zero => simp
    | succ a ih =>
      have d := drop a ha
      have p := ih (by omega)
      omega
  have d := chain m le_rfl
  have p := (lim m le_rfl).1
  exact le_trans (show m + 1 ≤ w 0 by omega)
    ((lim 0 (Nat.zero_le m)).2.trans (Nat.mul_le_mul_right _ start))

#print axioms exitOrMatch
#print axioms rails
#print axioms capacity
end MatchedDescent
