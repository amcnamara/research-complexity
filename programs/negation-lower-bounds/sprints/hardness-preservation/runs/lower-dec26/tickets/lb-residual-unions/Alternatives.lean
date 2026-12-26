import Std.Tactic

/- One common selected component per edge, even when the accepting
   component of the positive differs. Prefix counts include the first bit. -/
namespace Alternatives
variable {α β : Type}

abbrev Mask (α : Type) := α → Prop

open Classical in
noncomputable def bit (X : Mask α) (x : α) : Nat := if X x then 1 else 0

noncomputable def count (X : Mask α) : List α → Nat
  | [] => 0
  | x :: xs => bit X x + count X xs

noncomputable def score (w : α → Nat) (X : Mask α) : List α → Nat
  | [] => 0
  | x :: xs => bit X x * w x + score w X xs

def sorted (w : α → Nat) : Nat → List α → Prop
  | _, [] => True
  | top, x :: xs => w x ≤ top ∧ sorted w (w x) xs

def dominates (order : List α) (X Y : Mask α) : Prop :=
  ∀ t, count X (order.take t) ≤ count Y (order.take t)

/- l,r count the hits already seen in the two prefixes. -/
theorem weighted (w : α → Nat) (X Y : Mask α) (xs : List α) (top l r : Nat)
    (decreasing : sorted w top xs)
    (dom : ∀ t, l + count X (xs.take t) ≤ r + count Y (xs.take t)) :
    l * top + score w X xs ≤ r * top + score w Y xs := by
  have lr : l ≤ r := by simpa [count] using dom 0
  induction xs generalizing top l r with
  | nil => simpa [score] using Nat.mul_le_mul_right top lr
  | cons x xs ih =>
    rw [sorted] at decreasing
    have tail : ∀ t, (l + bit X x) + count X (xs.take t) ≤
        (r + bit Y x) + count Y (xs.take t) := by
      intro t
      simpa [count, Nat.add_assoc] using dom (t+1)
    have lr' : l + bit X x ≤ r + bit Y x := by simpa [count] using tail 0
    have h := ih (w x) (l + bit X x) (r + bit Y x) decreasing.2 tail lr'
    have slack := Nat.mul_le_mul_right (top - w x) lr
    rw [Nat.mul_sub, Nat.mul_sub] at slack
    have lx := Nat.mul_le_mul_left l decreasing.1
    have rx := Nat.mul_le_mul_left r decreasing.1
    rw [Nat.add_mul, Nat.add_mul] at h
    rw [score, score]
    omega

theorem threshold (w : α → Nat) (order : List α) (top quota : Nat)
    (decreasing : sorted w top order) (X Y : Mask α) (dom : dominates order X Y)
    (win : quota ≤ score w X order) : quota ≤ score w Y order := by
  apply Nat.le_trans win
  simpa using weighted w X Y order top 0 0 decreasing (by simpa [dominates] using dom)

def sparse (order : List α) (cut : Nat) (cap : Nat → Nat) (X : Mask α) : Prop :=
  ∀ t, 0 < t → count X (order.take t) ≤ if t < cut then 1 else cap t

def eligible (order : List α) (cut : Nat) (cap : Nat → Nat) (g : Mask α → Prop) : Prop :=
  ∃ X, sparse order cut cap X ∧ g X

theorem prefix_dom {x : α} {xs : List α} {cut : Nat} {cap : Nat → Nat}
    {X N : Mask α} (low : sparse (x :: xs) cut cap X) (first : N x)
    (high : ∀ t, cut ≤ t → cap t ≤ count N ((x :: xs).take t)) :
    dominates (x :: xs) X N := by
  intro t
  cases t with
  | zero => simp [count]
  | succ t =>
    apply Nat.le_trans (low (t+1) (Nat.zero_lt_succ _))
    split
    · simp [count, bit, first]
    · apply high
      omega

theorem one_mark {first : β → α} {rest : β → List α} {chosen : β}
    {g : β → Mask α → Prop} {cut : Nat} {cap : Nat → Nat}
    {P N : Mask α} {lost : α}
    (respect : ∀ i X Y, dominates (first i :: rest i) X Y → g i X → g i Y)
    (pick : ∀ i, eligible (first i :: rest i) cut cap (g i) →
      eligible (first chosen :: rest chosen) cut cap (g chosen))
    (thin : ∀ i, first i = lost → sparse (first i :: rest i) cut cap P)
    (high : ∀ t, cut ≤ t → cap t ≤ count N ((first chosen :: rest chosen).take t))
    (protect : ∀ i, first i = lost →
      eligible (first chosen :: rest chosen) cut cap (g chosen) → N (first chosen))
    (other : ∀ i, first i ≠ lost → g i P → g i N)
    (win : ∃ i, g i P) : ∃ i, g i N := by
  obtain ⟨i, yes⟩ := win
  by_cases eq : first i = lost
  · have ready := pick i ⟨P, thin i eq, yes⟩
    have hit := protect i eq ready
    obtain ⟨X, low, accept⟩ := ready
    exact ⟨chosen, respect chosen X N (prefix_dom low hit high) accept⟩
  · exact ⟨i, other i eq yes⟩

#print axioms weighted
#print axioms threshold
#print axioms prefix_dom
#print axioms one_mark
end Alternatives
