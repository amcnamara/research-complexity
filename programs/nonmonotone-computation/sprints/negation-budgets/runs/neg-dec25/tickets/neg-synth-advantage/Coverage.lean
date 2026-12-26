import Std

/- Discrete comparison averaging in middle.md. The endpoints are
   empirical counts on a common list. A weight contributes one interval
   (lo,hi], which may be empty. The sampled estimates are inputs. -/
namespace Coverage

abbrev Cell := Nat × Nat

def lengthThrough (m : Nat) (c : Cell) : Nat := min m c.2 - c.1
def hit (t : Nat) (c : Cell) : Nat := if c.1 < t ∧ t ≤ c.2 then 1 else 0

def total (f : Cell → Nat) : List Cell → Nat
  | [] => 0
  | c :: cs => f c + total f cs

theorem next (m : Nat) (cs : List Cell) :
    total (lengthThrough (m+1)) cs =
      total (lengthThrough m) cs + total (hit (m+1)) cs := by
  induction cs with
  | nil => simp [total]
  | cons c cs ih =>
    have one : lengthThrough (m+1) c = lengthThrough m c + hit (m+1) c := by
      unfold lengthThrough hit
      split <;> omega
    simp only [total, ih, one]
    omega

theorem upper (cs : List Cell) (m bound : Nat)
    (small : ∀ t, 0 < t → t ≤ m → total (hit t) cs ≤ bound) :
    total (lengthThrough m) cs ≤ m * bound := by
  induction m with
  | zero =>
    clear small
    induction cs with
    | nil => simp [total]
    | cons c cs ih => simpa [total, lengthThrough] using ih
  | succ m ih =>
    rw [next, Nat.succ_mul]
    exact Nat.add_le_add (ih fun t ht hm => small t ht (by omega))
      (small (m+1) (by omega) (by omega))

theorem extract (cs : List Cell) (m bound : Nat)
    (mass : m * bound < total (lengthThrough m) cs) :
    ∃ t, 0 < t ∧ t ≤ m ∧ bound < total (hit t) cs := by
  apply Classical.byContradiction
  intro failed
  have small := upper cs m bound fun t ht hm =>
    Nat.le_of_not_lt fun h => failed ⟨t,ht,hm,h⟩
  exact Nat.not_le_of_lt mass small

/-- Correct from the first to the last covered weight, including
    every intervening data word. -/
theorem span {α : Type} (f : α → Prop) (weight score : α → Nat)
    (lo hi : Nat → Nat)
    (yes : ∀ i x, i ≤ weight x → f x → hi i ≤ score x)
    (no : ∀ i x, weight x ≤ i → ¬f x → score x ≤ lo i)
    {first last t : Nat} (a : t ≤ hi first) (b : lo last < t)
    {x : α} (hx : first ≤ weight x) (hy : weight x ≤ last) :
    f x ↔ t ≤ score x := by
  constructor
  · exact fun h => Nat.le_trans a (yes first x hx h)
  · intro h
    exact Classical.byContradiction fun hf =>
      Nat.not_le_of_lt b (Nat.le_trans h (no last x hy hf))

/-- Means with denominator H, multiplied by 32H after the two
    selector operations. The no word has spare bit one, the yes word
    has spare bit zero. No correlation assumption on the original law. -/
theorem reversed {H gn gy yn yy : Nat} (pos : 0 < H)
    (g : gy ≤ H) (y : yy ≤ H) :
    2*(5*H+gy)+(15*H+2*yy) < 2*(5*H+gn+5*H)+(15*H+2*yn) := by omega

#print axioms next
#print axioms upper
#print axioms extract
#print axioms span
#print axioms reversed
end Coverage
