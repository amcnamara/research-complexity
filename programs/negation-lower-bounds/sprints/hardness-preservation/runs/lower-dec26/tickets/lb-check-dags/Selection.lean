import Std

/-!
Second moments for a family of relabellings and a selection observing the
whole sample. Clear denominators, listing atoms according to multiplicity.
Scores can be signed. No independence among the selections is assumed.
-/
namespace Selection

variable {A B Ω : Type}

def total (xs : List A) (f : A → Int) : Int := (xs.map f).sum

theorem add (xs : List A) (f g : A → Int) :
    total xs (fun x => f x + g x) = total xs f + total xs g := by
  induction xs with
  | nil => simp [total]
  | cons x xs ih => simp only [total, List.map_cons, List.sum_cons] at *; omega

theorem left (xs : List A) (c : Int) (f : A → Int) :
    total xs (fun x => c * f x) = c * total xs f := by
  induction xs with
  | nil => simp [total]
  | cons x xs ih => simp only [total, List.map_cons, List.sum_cons, Int.mul_add] at *; rw [ih]

theorem right (xs : List A) (c : Int) (f : A → Int) :
    total xs (fun x => f x * c) = total xs f * c := by
  simp only [Int.mul_comm _ c, left]

theorem swap (xs : List A) (ys : List B) (f : A → B → Int) :
    total xs (fun a => total ys (f a)) = total ys (fun b => total xs (fun a => f a b)) := by
  induction xs with
  | nil =>
    induction ys with
    | nil => simp [total]
    | cons b bs ih => simp [total] at ih ⊢; exact ih
  | cons x xs ih =>
    change total ys (f x) + total xs (fun a => total ys (f a)) =
      total ys (fun b => f x b + total xs (fun a => f a b))
    rw [add, ih]

theorem cap (xs : List A) (f : A → Int) (c : Int) (h : ∀ x ∈ xs, f x ≤ c) :
    total xs f ≤ (xs.length : Int) * c := by
  induction xs with
  | nil => simp [total]
  | cons x xs ih =>
    have u := h x (by simp)
    have v := ih (fun y hy => h y (List.mem_cons_of_mem x hy))
    simp only [total, List.map_cons, List.sum_cons, List.length_cons, Int.ofNat_succ,
      Int.add_mul, Int.one_mul] at *
    omega

-- Row bound after summing over the few overlapping preimages.
theorem energy (samples : List Ω) (moves : List A) (X : A → Ω → Int) (D : Int)
    (row : ∀ a ∈ moves, total moves (fun b =>
      total samples (fun s => X a s * X b s)) ≤ D) :
    total samples (fun s => total moves (fun a => X a s) * total moves (fun a => X a s))
      ≤ (moves.length : Int) * D := by
  have h : ∀ a, total samples (fun s => X a s * total moves (fun b => X b s)) =
      total moves (fun b => total samples (fun s => X a s * X b s)) := by
    intro a
    rw [swap moves samples (fun b s => X a s * X b s)]
    simp only [left]
  have q := cap moves (fun a => total samples (fun s =>
    X a s * total moves (fun b => X b s))) D (fun a ha => by
      have hrow := row a ha
      rw [← h a] at hrow
      exact hrow)
  rw [swap] at q
  simp only [right] at q
  exact q

theorem square (x : Int) : 0 ≤ x*x := by
  by_cases h : 0 ≤ x
  · exact Int.mul_nonneg h h
  · have a : 0 ≤ -x := by omega
    simpa only [Int.neg_mul_neg] using Int.mul_nonneg a a

theorem penalty (d t : Int) (keep : Bool) :
    (t+t) * (if keep then d else 0) ≤ d*d + t*t := by
  cases keep with
  | false =>
    simp only [Bool.false_eq_true, ↓reduceIte, Int.mul_zero]
    exact Int.add_le_add (square _) (square _)
  | true =>
    have p := square (d-t)
    simp only [Int.sub_mul, Int.mul_sub, Int.mul_comm d t] at p
    simp only [↓reduceIte, Int.add_mul]
    omega

-- A subset of the fixed image can depend on every entry of every row.
theorem adaptive (image : List A) (samples : List Ω) (d : A → Ω → Int)
    (keep : A → Ω → Bool) (t : Int) (pos : 0 < t)
    (moment : ∀ a ∈ image,
      total samples (fun s => d a s * d a s) ≤ (samples.length : Int) * (t*t)) :
    total samples (fun s => total image (fun a => if keep a s then d a s else 0)) ≤
      (image.length : Int) * ((samples.length : Int) * t) := by
  rw [swap]
  apply cap
  intro a ha
  have hp : (t+t) * total samples (fun s => if keep a s then d a s else 0) ≤
      total samples (fun s => d a s * d a s) + (samples.length : Int) * (t*t) := by
    rw [← left]
    clear moment ha
    induction samples with
    | nil => simp [total]
    | cons s ss ih =>
      have h := penalty (d a s) t (keep a s)
      simp only [total, List.map_cons, List.sum_cons, List.length_cons, Int.ofNat_succ,
        Int.add_mul, Int.one_mul] at ih ⊢
      rw [Int.add_mul] at h
      omega
  have ub := moment a ha
  apply Int.le_of_mul_le_mul_left (a := t+t) _ (by omega)
  rw [Int.mul_comm (t+t) ((samples.length : Int) * t), Int.mul_assoc, Int.mul_add, Int.mul_add]
  omega

#print axioms energy
#print axioms adaptive
end Selection
