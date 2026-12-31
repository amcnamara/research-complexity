-- The fold is a difference of two positive wires. Strict records rule out
-- every internal comparison tie, including ties on a shared bypass.
namespace OrderedWalls

abbrev Tags := List (Int × Bool)

def total : Tags → Int
  | [] => 0
  | (w, _) :: xs => w + total xs

def selected : Tags → Bool → Int
  | [], _ => 0
  | (w, b) :: xs, c => (if b = c then 0 else w) + selected xs c

def separated (r : Int) : Tags → Prop
  | [] => True
  | (w, _) :: xs => total xs + 2 * r < w ∧ separated r xs

def strict : Tags → Int → Int → Prop
  | [], t, y => t = y
  | x :: xs, t, y =>
    (2*t < total (x :: xs) ∧ strict xs t y) ∨
    (total (x :: xs) < 2*t ∧ strict xs (total (x :: xs) - t) y)

def residual : Tags → Bool → Int → Int
  | [], _, e => e
  | (_, b) :: xs, c, e => residual xs b (if b = c then e else -e)

theorem complement (xs : Tags) (c : Bool) :
    selected xs c + selected xs (!c) = total xs := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    obtain ⟨w, b⟩ := x
    simp only [selected, total]
    cases b <;> cases c <;> simp_all <;> omega

theorem bounds (xs : Tags) (c : Bool) (r : Int) (hr : 0 ≤ r)
    (h : separated r xs) : 0 ≤ selected xs c ∧ selected xs c ≤ total xs := by
  induction xs with
  | nil => simp [selected, total]
  | cons x xs ih =>
    obtain ⟨w, b⟩ := x
    simp only [separated] at h
    specialize ih h.2
    simp only [selected, total]
    split <;> omega

theorem all_centres (xs : Tags) (c : Bool) (e r : Int)
    (he : -r ≤ e ∧ e ≤ r) (h : separated r xs) :
    strict xs (selected xs c + e) (residual xs c e) := by
  induction xs generalizing c e with
  | nil => simp [strict, selected, residual]
  | cons x xs ih =>
    obtain ⟨w, b⟩ := x
    simp only [separated] at h
    have hb := bounds xs c r (by omega) h.2
    simp only [strict, total, selected, residual]
    by_cases eq : b = c
    · subst b
      simp only [if_true, Int.zero_add]
      exact Or.inl ⟨by omega, ih c e he h.2⟩
    · simp only [if_neg eq]
      have hc := complement xs c
      have bb : b = !c := by cases b <;> cases c <;> simp_all
      right
      constructor
      · omega
      · rw [show w + total xs - (w + selected xs c + e) =
              selected xs b + (-e) by rw [bb]; omega]
        exact ih b (-e) (by omega) h.2

theorem wire_step (l r z : Int) :
    (l+r) - max (r+r) (l+l+z) = min (l-r) (-z-(l-r)) := by omega

theorem unit_sign (xs : Tags) (c : Bool) :
    (∀ e, residual xs c e = e) ∨ (∀ e, residual xs c e = -e) := by
  induction xs generalizing c with
  | nil => exact Or.inl (fun _ => rfl)
  | cons x xs ih =>
    obtain ⟨w, b⟩ := x
    simp only [residual]
    by_cases h : b = c
    · subst c
      simpa using ih b
    · rcases ih b with ih|ih <;> simp [h, ih]

#print axioms all_centres
#print axioms wire_step
#print axioms unit_sign
end OrderedWalls
