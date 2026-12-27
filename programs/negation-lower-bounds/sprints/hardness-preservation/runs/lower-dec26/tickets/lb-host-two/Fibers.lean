import Std

namespace Two.Fibers
variable {A B : Type}

def draws (xs : List A) : Nat → List (List A)
  | 0 => [[]]
  | n + 1 => xs.flatMap (fun x => (draws xs n).map (List.cons x))

theorem countDraws (xs : List A) (p : A → Bool) (r : Nat) :
    ((draws xs r).filter (fun l => l.all p)).length = (xs.filter p).length ^ r := by
  induction r with
  | zero => simp [draws]
  | succ n ih =>
    rw [draws, Nat.pow_succ, ←ih, Nat.mul_comm]
    clear ih
    generalize draws xs n = ys
    have none : (ys.filter (fun _ => false)).length = 0 := by
      induction ys with
      | nil => rfl
      | cons y t ht => simp [ht]
    induction xs with
    | nil => simp
    | cons x rest hyp =>
      cases h : p x <;>
        simp [List.flatMap_cons, List.filter_append, List.filter_map, Function.comp_def,
              List.filter_cons, h, hyp, none, Nat.add_mul, Nat.add_comm]

theorem swapSum (xs : List A) (ys : List B) (p : A → B → Bool) :
    (xs.map (fun x => (ys.filter (p x)).length)).sum =
    (ys.map (fun y => (xs.filter (fun x => p x y)).length)).sum := by
  induction xs with
  | nil =>
    have h : (ys.map (fun _ => (0 : Nat))).sum = 0 := by
      induction ys with
      | nil => rfl
      | cons y t ht => simpa using ht
    simp [h]
  | cons x rest ih =>
    rw [List.map_cons, List.sum_cons, ih]
    clear ih
    induction ys with
    | nil => simp
    | cons y tail hyp =>
      cases h : p x y <;> simp [List.filter_cons, h] at hyp ⊢ <;> omega

/-- Each T is a candidate hidden set. Each x in xs is an inside
    word of the same label. Clearing the denominator gives (2). -/
theorem moment (ts : List A) (xs : List B) (inside : A → B → Bool) (r : Nat) :
    (ts.map (fun t => (xs.filter (inside t)).length ^ r)).sum =
      ((draws xs r).map (fun l => (ts.filter (fun t => l.all (inside t))).length)).sum := by
  have h := swapSum ts (draws xs r) (fun t l => l.all (inside t))
  simpa only [countDraws] using h

/-- Apply within a single accepting transcript. At most half of the
    class contains every hidden pivot. All other words are false positives. -/
theorem errors (all kept mistakes : Nat) (thin : 2*kept ≤ all)
    (sound : all ≤ kept + mistakes) : all ≤ 2*mistakes := by omega

theorem frozen (label : A → B) (x : A) (contains : A → Prop) (accept : A → Prop)
    (same : ∀ y, label y = label x → accept y)
    (sound : ∀ y, accept y → contains y)
    (miss : ∃ y, label y = label x ∧ ¬contains y) : False := by
  obtain ⟨y, hy, hn⟩ := miss
  exact hn (sound y (same y hy))

#print axioms moment
#print axioms errors
#print axioms frozen
end Two.Fibers
