import Std

/- A group of positions in one gate. For each position store just
   the list of unpaid R indices among its at most three occurrences. -/
namespace Suffix
variable {I : Type} [DecidableEq I]

def hits (a : I) : List I → Nat
  | [] => 0
  | i :: is => (if i = a then 1 else 0) + hits a is

theorem allHits (a : I) (xs : List I) (h : ∀ i ∈ xs, i = a) :
    hits a xs = xs.length := by
  induction xs with
  | nil => rfl
  | cons i is ih =>
    rw [hits, if_pos (h i List.mem_cons_self), ih (fun j hj => h j (List.mem_cons_of_mem _ hj))]
    simp [Nat.add_comm]

def sumRows (f : List I → Nat) : List (List I) → Nat
  | [] => 0
  | xs :: xss => f xs + sumRows f xss

def misses (a : I) (xs : List I) := if hits a xs = xs.length then 0 else 1

theorem offCentre (a : I) (xss : List (List I))
    (cap : ∀ xs ∈ xss, xs.length ≤ 3) :
    sumRows List.length xss ≤ sumRows (hits a) xss + 3 * sumRows (misses a) xss := by
  induction xss with
  | nil => simp [sumRows]
  | cons xs xss ih =>
    have c := cap xs List.mem_cons_self
    have t := ih (fun ys h => cap ys (List.mem_cons_of_mem _ h))
    simp only [sumRows, misses, Nat.mul_add] at t ⊢
    split <;> omega

theorem largest (a : I) (xss : List (List I)) (b : Nat)
    (cap : ∀ xs ∈ xss, xs.length ≤ 3)
    (maximum : ∀ i, sumRows (hits i) xss ≤ b) :
    sumRows List.length xss - b ≤ 3 * sumRows (misses a) xss := by
  have h := offCentre a xss cap
  have := maximum a
  omega

/-- Two extra names spent outside the fixed list leave no bypass.
    The two large indices need not come from positions in the block. -/
theorem paired {extra : I → Prop} (a b : I)
    (small : ∀ x y z, extra x → extra y → extra z → x = y ∨ x = z ∨ y = z)
    (paid : I → Prop) (ha : ¬paid a) (hb : ¬paid b) :
    (¬extra a ∨ ¬extra b) ∨ a = b ∨ ∀ x, paid x → ¬extra x := by
  by_cases left : extra a
  · by_cases right : extra b
    · by_cases same : a = b
      · exact Or.inr (Or.inl same)
      refine Or.inr (Or.inr ?_)
      intro x hp ex
      rcases small a b x left right ex with e | e | e
      · exact same e
      · exact ha (e.symm ▸ hp)
      · exact hb (e.symm ▸ hp)
    · exact Or.inl (Or.inr right)
  · exact Or.inl (Or.inl left)

/-- b is the maximum number at one coordinate, t the remaining
    occurrences, h those on records with one weak field, z the
    positions with no unpaid occurrence. A loss covers omitted bits. -/
theorem half (k w b t h z loss : Nat) (wide : k ≤ w)
    (population : 2*k ≤ loss + z + b + t)
    (capacity : h ≤ b + t)
    (location : h ≤ t ∨ b ≤ w) :
    h ≤ z + loss + 2*(w-k) + 2*t := by
  omega

#print axioms allHits
#print axioms offCentre
#print axioms largest
#print axioms paired
#print axioms half
end Suffix
