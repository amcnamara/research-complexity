import Std

/-! Counting transitions between two lists of chains after clearing a common denominator. -/
namespace Alternation.Balance

variable {α : Type}

def mass (xs : List α) (f : α → Nat) := (xs.map f).sum

theorem plus (xs : List α) (f g : α → Nat) :
    mass xs (fun a => f a + g a) = mass xs f + mass xs g := by
  induction xs with
  | nil => simp [mass]
  | cons a xs ih =>
    simp only [mass, List.map_cons, List.sum_cons] at *
    omega

theorem swap (xs ys : List α) (w : α → α → Nat)
    (sym : ∀ a b, w a b = w b a) :
    mass xs (fun a => mass ys (w a)) = mass ys (fun b => mass xs (w b)) := by
  induction xs with
  | nil =>
    induction ys with
    | nil => rfl
    | cons b ys ih =>
      change 0 = 0 + mass ys (fun a => mass [] (w a))
      rw [Nat.zero_add]
      exact ih
  | cons a xs ih =>
    change mass ys (w a) + mass xs (fun a => mass ys (w a)) =
      mass ys (fun b => w b a + mass xs (w b))
    rw [ih, plus]
    have eq : w a = (fun b => w b a) := funext (sym a)
    rw [eq]

theorem bound (xs : List α) (f : α → Nat) (lo hi : Nat)
    (h : ∀ x ∈ xs, lo ≤ f x ∧ f x ≤ hi) :
    xs.length * lo ≤ mass xs f ∧ mass xs f ≤ xs.length * hi := by
  induction xs with
  | nil => simp [mass]
  | cons x xs ih =>
    have a := h x (by simp)
    have b := ih (fun z hz => h z (List.mem_cons_of_mem _ hz))
    simp only [mass, List.length_cons, Nat.succ_mul, List.map_cons, List.sum_cons] at *
    omega

/-- From each chain in the event retain truth with mass at least keep.
From every true chain reach the event with mass at most hit. -/
theorem transfer (event truth : List α) (w : α → α → Nat)
    (sym : ∀ a b, w a b = w b a) (keep hit : Nat)
    (stay : ∀ a ∈ event, keep ≤ mass truth (w a))
    (rare : ∀ b ∈ truth, mass event (w b) ≤ hit) :
    event.length * keep ≤ truth.length * hit := by
  let f := fun a => mass truth (w a)
  have bounded (xs : List α) (a : α) (h : a ∈ xs) : f a ≤ mass xs f := by
    induction xs with
    | nil => simp at h
    | cons x xs ih =>
      change f a ≤ f x + mass xs f
      rcases List.mem_cons.mp h with eq|mem
      · subst a
        omega
      · have := ih mem
        omega
  have h := (bound event f keep (mass event f)
    (fun a ha => ⟨stay a ha, bounded event a ha⟩)).1
  have g := (bound truth (fun b => mass event (w b)) 0 hit
    (fun b hb => ⟨Nat.zero_le _, rare b hb⟩)).2
  rw [← swap event truth w sym] at g
  exact Nat.le_trans h g

#print axioms swap
#print axioms transfer
end Alternation.Balance
