import Std

/- For one fixed local record, index tests by a pin set together with
   its prescribed values. A seed can be counted by any number of tests.
   The witness is allowed to depend on the seed. -/
namespace Pins

def count {α : Type} (p : α → Bool) : List α → Nat
  | [] => 0
  | x :: xs => (if p x then 1 else 0) + count p xs

theorem either {α : Type} (p q : α → Bool) (xs : List α) :
    count (fun x => p x || q x) xs ≤ count p xs + count q xs := by
  induction xs with
  | nil => simp [count]
  | cons x xs ih =>
    simp only [count]
    by_cases a : p x = true <;> by_cases b : q x = true <;> simp [a,b] <;> omega

theorem adaptive {α β : Type} (xs : List α) (tests : List β)
    (bad : β → α → Bool) (budget : β → Nat)
    (cap : ∀ t ∈ tests, count (bad t) xs ≤ budget t) :
    count (fun x => tests.any (fun t => bad t x)) xs ≤
      (tests.map budget).sum := by
  induction tests with
  | nil =>
    simp only [List.map_nil, List.sum_nil, List.any_nil]
    induction xs with
    | nil => simp [count]
    | cons x xs step => simp [count, step]
  | cons t ts ih =>
    have h := cap t (by simp)
    have ht := ih (fun a ha => cap a (by simp [ha]))
    simp only [List.any_cons, List.map_cons, List.sum_cons]
    exact Nat.le_trans (either (bad t) (fun x => ts.any (fun u => bad u x)) xs)
      (Nat.add_le_add h ht)

#print axioms adaptive
end Pins
