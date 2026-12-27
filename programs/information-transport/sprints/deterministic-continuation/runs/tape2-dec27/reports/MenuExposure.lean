import Std

/- The list represents distinct masks on one fixed support for one good
   planting. Each bad predicate refers to a fixed convention on the whole
   comparison domain. A selector may use the actual sampled mask. -/
namespace MenuExposure

variable {X R : Type}

def count (p : X → Bool) (xs : List X) : Nat := (xs.filter p).length

theorem split (p : X → Bool) (xs : List X) :
    count p xs + count (fun x => !(p x)) xs = xs.length := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    unfold count at *
    cases e : p x <;> simp [e] <;> omega

theorem remove (yes : X → Bool) (xs : List X)
    (small : 2 * count yes xs ≤ xs.length) :
    xs.length ≤ 2 * count (fun x => !(yes x)) xs := by
  have := split yes xs
  omega

theorem union (p q : X → Bool) (xs : List X) :
    count (fun x => p x || q x) xs ≤ count p xs + count q xs := by
  induction xs with
  | nil => simp [count]
  | cons x xs ih =>
    unfold count at *
    cases e : p x <;> cases f : q x <;> simp [e,f] <;> omega

theorem mono (p q : X → Bool) (xs : List X)
    (imp : ∀ x ∈ xs, p x = true → q x = true) :
    count p xs ≤ count q xs := by
  induction xs with
  | nil => simp [count]
  | cons x xs ih =>
    have ex := imp x (by simp)
    have tail := ih (fun y h => imp y (by simp [h]))
    unfold count at *
    cases e : p x <;> cases f : q x <;> simp [e,f] at ex ⊢ <;> omega

theorem menus (bad : R → X → Bool) (xs : List X) (rs : List R) (cap : Nat)
    (bound : ∀ r ∈ rs, count (bad r) xs ≤ cap) :
    count (fun x => rs.any (fun r => bad r x)) xs ≤ rs.length * cap := by
  induction rs with
  | nil => simp [count]
  | cons r rs ih =>
    have one := bound r (by simp)
    have more := ih (fun s h => bound s (by simp [h]))
    simp only [List.any_cons, List.length_cons, Nat.succ_mul]
    apply Nat.le_trans (union (bad r) (fun x => rs.any (fun s => bad s x)) xs)
    omega

theorem adaptive (bad : R → X → Bool) (xs : List X) (rs : List R) (cap : Nat)
    (bound : ∀ r ∈ rs, count (bad r) xs ≤ cap)
    (pick : X → R) (legal : ∀ x ∈ xs, pick x ∈ rs) :
    count (fun x => bad (pick x) x) xs ≤ rs.length * cap := by
  apply Nat.le_trans _ (menus bad xs rs cap bound)
  apply mono
  intro x hx fails
  exact List.any_eq_true.mpr ⟨pick x, legal x hx, fails⟩

#print axioms remove
#print axioms adaptive
end MenuExposure
