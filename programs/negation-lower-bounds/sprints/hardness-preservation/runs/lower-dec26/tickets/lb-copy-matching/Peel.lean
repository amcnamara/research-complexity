import Std

/- Weighted peeling. Each row stands for one wire with a positive integral
   multiplicity, even when only one of its occurrences was fixed. -/
namespace WeightedPeel

structure Input where
  count : Nat
  value : Bool
  reply : Bool

def total : List Input → Nat
  | [] => 0
  | x :: xs => x.count + total xs

def ones : List Input → Nat
  | [] => 0
  | x :: xs => (if x.value then x.count else 0) + ones xs

def votes : List Input → Nat
  | [] => 0
  | x :: xs => (if x.reply then x.count else 0) + votes xs

theorem enough (xs : List Input)
    (h : ∀ x ∈ xs, x.value = false → x.reply = true) :
    total xs ≤ votes xs + ones xs := by
  induction xs with
  | nil => simp [total]
  | cons x xs ih =>
    have hx := h x (by simp)
    have rest := ih (fun a ha => h a (by simp [ha]))
    simp only [total, votes, ones]
    cases ev : x.value
    · simp [hx ev]; omega
    · simp; omega

theorem allVotes (xs : List Input) (h : ∀ x ∈ xs, x.reply = true) :
    votes xs = total xs := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    simp [votes, total, h x (by simp), ih (fun a ha => h a (by simp [ha]))]

theorem few (xs : List Input)
    (h : ∀ x ∈ xs, x.value = true → x.reply = false) :
    votes xs + ones xs ≤ total xs := by
  induction xs with
  | nil => simp [total, ones, votes]
  | cons x xs ih =>
    have hx := h x (by simp)
    have rest := ih (fun a ha => h a (by simp [ha]))
    simp only [total, votes, ones]
    cases ev : x.value
    · simp; split <;> omega
    · simp [hx ev]; omega

/-- If a copy of an active bit is removed, the weight goes down by one.
    For an inactive bit the forced value is at least the original. -/
theorem localReply (b live child : Bool) (q a d : Nat)
    (mono : live = true → child = true)
    (same : b = true → child = live)
    (high : a + d < q → live = true) (low : live = true → a ≤ q)
    (present : b = true → 0 < q) (hd : 0 < d) :
    let r := q - (if b then 1 else 0)
    let reply := decide (r ≥ a ∧ (r > a + d - 1 ∨ child = true))
    (live = true → b = false → reply = true) ∧
    (live = true → a < q → reply = true) ∧
    (live = false → a < q → b = true → reply = false) := by
  cases b <;> cases live <;> cases child <;> simp_all <;> omega

/-- The final test conjoins the bottom slice with the weighted vote. -/
theorem peel (xs : List Input) (a : Nat) (live : Bool)
    (low : live = true → a ≤ ones xs)
    (unused : live = true → ∀ x ∈ xs, x.value = false → x.reply = true)
    (above : live = true → a < ones xs → ∀ x ∈ xs, x.reply = true)
    (reject : live = false → a < ones xs →
      ∀ x ∈ xs, x.value = true → x.reply = false) :
    ((a < ones xs ∨ (a = ones xs ∧ live = true)) ∧
      total xs ≤ votes xs + a) ↔ live = true := by
  constructor
  · rintro ⟨h, count⟩
    rcases h with lt | h
    · cases e : live with
      | true => rfl
      | false =>
        have := few xs (reject e lt)
        omega
    · exact h.2
  · intro h
    have := low h
    by_cases eq : a = ones xs
    · exact ⟨Or.inr ⟨eq, h⟩, eq.symm ▸ enough xs (unused h)⟩
    · have lt : a < ones xs := by omega
      exact ⟨Or.inl lt, by rw [allVotes _ (above h lt)]; omega⟩

#print axioms localReply
#print axioms peel
end WeightedPeel
