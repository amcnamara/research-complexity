import Std

/-!
Lists are edge positions in a fixed enumeration. A sublist retains the order.
Evaluate each coefficient separately in Int. The graph-specific input to
sparse is the existence of an inert edge in every discarded support.
-/

namespace RootSieve
variable {α : Type}

private theorem congrTwo (op : Int → Int → Int) {a b c d : Int}
    (h : a = c) (k : b = d) : op a b = op c d := by rw [h, k]

def subs (f : List α → Int) : List α → Int
  | [] => f []
  | a :: xs => subs (fun ys => f (a :: ys)) xs + subs f xs

def diff (f : List α → Int) : List α → Int
  | [] => f []
  | a :: xs => diff (fun ys => f (a :: ys) - f ys) xs

theorem recover (f : List α → Int) (xs : List α) :
    subs (diff f) xs = f xs := by
  induction xs generalizing f with
  | nil => rfl
  | cons a xs ih =>
    rw [subs, show (fun ys => diff f (a :: ys)) =
      diff (fun ys => f (a :: ys) - f ys) from rfl, ih, ih]
    omega

theorem agree (f g : List α → Int) (xs : List α)
    (h : ∀ ys, ys.Sublist xs → f ys = g ys) : subs f xs = subs g xs := by
  induction xs generalizing f g with
  | nil => exact h [] .slnil
  | cons a xs ih =>
    rw [subs, subs]
    exact congrTwo (· + ·)
      (ih _ _ (fun ys hy => h (a :: ys) (hy.cons₂ a)))
      (ih _ _ (fun ys hy => h ys (hy.cons a)))

theorem zero (f : List α → Int) (xs : List α)
    (h : ∀ ys, ys.Sublist xs → f ys = 0) : diff f xs = 0 := by
  induction xs generalizing f with
  | nil => exact h [] .slnil
  | cons a xs ih =>
    rw [diff]
    apply ih
    intro ys hy
    rw [h _ (hy.cons₂ a), h _ (hy.cons a)]
    rfl

def Inert (f : List α → Int) (pre : List α) (a : α) (post : List α) : Prop :=
  ∀ l r, l.Sublist pre → r.Sublist post → f (l ++ (a :: r)) = f (l ++ r)

theorem cancel (f : List α → Int) (pre : List α) (a : α) (post : List α)
    (h : Inert f pre a post) : diff f (pre ++ (a :: post)) = 0 := by
  induction pre generalizing f with
  | nil =>
    rw [List.nil_append, diff]
    apply zero
    intro r hr
    have he : f (a :: r) = f r := h [] r .slnil hr
    rw [he]
    omega
  | cons b pre ih =>
    rw [List.cons_append, diff]
    apply ih
    intro l r hl hr
    exact congrTwo (· - ·) (h (b :: l) r (hl.cons₂ b) hr) (h l r (hl.cons b) hr)

theorem sparse (f : List α → Int) (xs : List α) (keep : List α → Bool)
    (inert : ∀ s, s.Sublist xs → keep s = false →
      ∃ pre a post, s = pre ++ a :: post ∧ Inert f pre a post) :
    subs (fun s => if keep s then diff f s else 0) xs = f xs := by
  refine Eq.trans (agree _ (diff f) xs ?_) (recover f xs)
  intro s hs
  cases hv : keep s with
  | true => rfl
  | false =>
    obtain ⟨pre, a, post, rfl, h⟩ := inert s hs hv
    exact (cancel f pre a post h).symm

-- Used with the list of forbidden edges actually duplicated by a simple completion.
theorem exclude (xs : List α) :
    diff (fun _ => 1) xs = if xs.isEmpty then 1 else 0 := by
  cases xs with
  | nil => rfl
  | cons x xs =>
    rw [diff]
    exact zero _ xs (fun _ _ => rfl)

#print axioms recover
#print axioms cancel
#print axioms sparse
#print axioms exclude
end RootSieve
