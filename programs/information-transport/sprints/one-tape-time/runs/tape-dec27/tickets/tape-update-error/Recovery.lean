import Std

/- A common finite random labeling serves the entire stream. After a
   detected mismatch keep the actual token and the entire remaining
   stream. A missing or extra token at an end is detected exactly. -/
namespace Recovery

variable {A B S : Type} [DecidableEq A] [DecidableEq B]

def rebuild (c : A → B) : List A → List A → List A
  | [], xs => xs
  | _ :: _, [] => []
  | a :: expected, b :: actual =>
    if c a = c b then a :: rebuild c expected actual else b :: actual

/-- Either recovery is exact for every labeling, or one fixed pair of
    distinct tokens controls all possible failures. -/
theorem first (expected actual : List A) :
    (∀ c : A → B, rebuild c expected actual = actual) ∨
    (∃ a b : A, a ≠ b ∧ ∀ c : A → B, c a ≠ c b →
      rebuild c expected actual = actual) := by
  induction expected generalizing actual with
  | nil => exact .inl fun _ => rfl
  | cons a e ih =>
    cases actual with
    | nil => exact .inl fun _ => rfl
    | cons b x =>
      by_cases h : a = b
      · subst b
        rcases ih x with good | ⟨u, v, neq, works⟩
        · exact .inl fun c => by simp [rebuild, good c]
        · refine .inr ⟨u, v, neq, ?_⟩
          intro c diff
          simp [rebuild, works c diff]
      · refine .inr ⟨a, b, h, ?_⟩
        intro c diff
        simp [rebuild, diff]

def count (bad : S → Bool) : List S → Nat
  | [] => 0
  | s :: ss => (if bad s then 1 else 0) + count bad ss

theorem subset {p q : S → Bool} (h : ∀ s, p s = true → q s = true)
    (seeds : List S) : count p seeds ≤ count q seeds := by
  induction seeds with
  | nil => exact Nat.le_refl _
  | cons s ss ih =>
    simp only [count]
    apply Nat.add_le_add _ ih
    by_cases e : p s = true
    · simp [e, h s e]
    · simp [e]

/-- For any decision rule, including one that distinguishes several
    different accepted words, the fraction of wrong answers is at most
    the pairwise collision fraction 1/d. The list permits multiplicity. -/
theorem full_domain (d : Nat) (seeds : List S) (color : S → A → B)
    (bound : ∀ a b, a ≠ b →
      d * count (fun s => decide (color s a = color s b)) seeds ≤ seeds.length)
    (expected actual : List A) (answer : List A → Bool) :
    d * count (fun s => decide
      (answer (rebuild (color s) expected actual) ≠ answer actual)) seeds
      ≤ seeds.length := by
  rcases first (B := B) expected actual with good | ⟨u, v, neq, works⟩
  · clear bound
    induction seeds with
    | nil => simp [count]
    | cons s ss ih =>
      simp only [count, good, ne_eq, not_true_eq_false, decide_false,
        Bool.false_eq_true, if_false, Nat.zero_add, List.length_cons] at *
      exact Nat.le.step ih
  · refine Nat.le_trans (Nat.mul_le_mul_left _ (subset ?_ seeds)) (bound u v neq)
    intro s
    by_cases h : color s u = color s v
    · simp [h]
    · simp [works (color s) h]

#print axioms first
#print axioms full_domain

end Recovery
