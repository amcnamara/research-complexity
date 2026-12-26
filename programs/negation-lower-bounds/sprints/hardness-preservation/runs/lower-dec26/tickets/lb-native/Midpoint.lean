import Std

/-!
The sum and squared length of a pair identify its midpoint and radius.
A color class with separated left endpoints then has no charged cross pair.
This also checks reflected mask routing and the abstract input transfer.
-/
namespace NativeHC

variable {I : Type}

def dist : List I → (I → Int) → (I → Int) → Int
  | [], _, _ => 0
  | i :: is, x, y => (x i - y i) * (x i - y i) + dist is x y

def mate (s x : I → Int) (i : I) := s i - x i

theorem mirror (s x : I → Int) : mate s (mate s x) = x := by
  funext i
  simp only [mate]
  omega

private theorem square (s a b : Int) :
    (a - (s - b)) * (a - (s - b)) + (a - (s - b)) * (a - (s - b)) +
      (a - b) * (a - b) + (a - b) * (a - b) =
    (a - (s - a)) * (a - (s - a)) + (b - (s - b)) * (b - (s - b)) := by
  simp only [Int.sub_mul, Int.mul_sub, Int.mul_comm]
  omega

theorem identity (is : List I) (s a b : I → Int) :
    2 * (dist is a (mate s b) + dist is a b) =
      dist is a (mate s a) + dist is b (mate s b) := by
  induction is with
  | nil => simp [dist]
  | cons i is ih =>
    have step := square (s i) (a i) (b i)
    simp only [dist, mate] at *
    omega

/-- The union of *all* charged pairs has squared distance at least lo. -/
theorem induced (is : List I) (s a b : I → Int) (lo width : Int)
    (ha : dist is a (mate s a) ≤ lo + width)
    (hb : dist is b (mate s b) ≤ lo + width)
    (apart : width < dist is a b) :
    dist is a (mate s b) < lo := by
  have eq := identity is s a b
  omega

/-- After the slots have fixed one panel, its match edges read that panel's
flags. Off-diagonal edges are free because the panel is induced. -/
theorem flags {A B P : Type} {m : Nat} (g : (Fin m → Bool) → Prop)
    (mono : ∀ x y, (∀ i, x i = true → y i = true) → g x → g y)
    (L : P → Fin m → A) (R : P → Fin m → B)
    (edge : A → B → Prop) (X : P → Fin m → Bool)
    (diag : ∀ p i, edge (L p i) (R p i) ↔ X p i = true)
    (cross : ∀ p i j, i ≠ j → edge (L p i) (R p j)) :
    (∃ p x, g x ∧ ∀ i j, x i = true → edge (L p i) (R p j)) ↔ ∃ p, g (X p) := by
  constructor
  · rintro ⟨p,x,hg,h⟩
    exact ⟨p, mono x _ (fun i hi => (diag p i).mp (h i i hi)) hg⟩
  · rintro ⟨p,hg⟩
    refine ⟨p, X p, hg, ?_⟩
    intro i j hi
    by_cases e : i = j
    · subst j
      exact (diag p i).mpr hi
    exact cross p i j e


/-- One stage per offset bit. Inputs to a query at j are always at indices at
most j. Negative indices are filled with false. -/
def route (x : Int → Bool) : List Nat → Int → Bool
  | [], j => x j
  | a :: rest, j =>
    if 0 ≤ j - (a : Int) then route x rest (j - (a : Int)) else false

theorem routed (x : Int → Bool) (zero : ∀ j, j < 0 → x j = false)
    (steps : List Nat) (j : Int) :
    route x steps j = x (j - (steps.sum : Int)) := by
  induction steps generalizing j with
  | nil => simp [route]
  | cons a rest ih =>
    simp only [route, List.sum_cons, Int.natCast_add]
    split
    · rw [ih]
      congr 1
      omega
    · exact (zero _ (by omega)).symm

/-- Left indices in [0,H] are stored at H - index. A shift by the
encoded sum sends the mask precisely to the reflected right endpoints. -/
theorem addresses {m : Nat} (H : Int) (left : Fin m → Int)
    (bound : ∀ i, left i ≤ H) (mask : Int → Bool)
    (stored : ∀ j, mask j = true ↔ ∃ i, j = H - left i)
    (steps : List Nat) (y : Int) :
    route mask steps (H + y) = true ↔ ∃ i, y = (steps.sum : Int) - left i := by
  have zero (j : Int) (neg : j < 0) : mask j = false := by
    cases eq : mask j with
    | false => rfl
    | true =>
      obtain ⟨i,hi⟩ := (stored j).mp eq
      have := bound i
      omega
  rw [routed mask zero, stored]
  exact exists_congr fun i => by omega

#print axioms routed
#print axioms addresses

#print axioms mirror
#print axioms identity
#print axioms induced
#print axioms flags
end NativeHC
