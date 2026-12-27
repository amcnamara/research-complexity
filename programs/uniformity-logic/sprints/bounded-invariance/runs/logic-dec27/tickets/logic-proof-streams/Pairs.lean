import Std

namespace IntervalBits

structure Span where
  first : Nat
  last : Nat
  valid : first ≤ last

-- A multiset list may contain equal intervals for distinct labels.
def cover (xs : List Span) (i : Nat) : Nat :=
  (xs.filter fun y => decide (y.first ≤ i ∧ i ≤ y.last)).length

def meet (x : Span) (xs : List Span) : Nat :=
  (xs.filter fun y => decide (x.first ≤ y.last ∧ y.first ≤ x.last)).length

def pairs : List Span → Nat
  | [] => 0
  | x::xs => meet x xs + pairs xs

-- Nonincreasing first times. The tail consists of earlier starts,
-- with arbitrary tie breaking, so intersecting pairs are paid once.
theorem intersections (xs : List Span) (k : Nat)
    (sorted : xs.Pairwise (fun x y => y.first ≤ x.first))
    (cap : ∀ i, cover xs i ≤ k) :
    pairs xs ≤ k * xs.length := by
  induction xs with
  | nil => simp [pairs]
  | cons x xs ih =>
    obtain ⟨earlier, rest⟩ := List.pairwise_cons.mp sorted
    have small : ∀ i, cover xs i ≤ k := by
      intro i
      specialize cap i
      unfold cover at cap ⊢
      simp only [List.filter_cons] at cap
      split at cap <;> simp_all only [List.length_cons] <;> omega
    have here : meet x xs = cover xs x.first := by
      unfold meet cover
      congr 1
      apply List.filter_congr
      intro y hy
      simp [earlier y hy, Nat.le_trans (earlier y hy) x.valid]
    rw [pairs, here, List.length_cons, Nat.mul_succ]
    rw [Nat.add_comm (k * xs.length) k]
    exact Nat.add_le_add (small x.first) (ih rest small)

-- Integer bits, in negative log probability units. Each fixed vertex
-- costs its interval and at most k bits for its share of the answers.
theorem weightBound (xs : List Span) (k u w d W loss : Nat)
    (sorted : xs.Pairwise (fun x y => y.first ≤ x.first))
    (cap : ∀ i, cover xs i ≤ k) (price : 2*d + k ≤ u)
    (paid : u * xs.length ≤ W)
    (lower : loss ≤ w + u + W + 2*d*xs.length + pairs xs)
    (upper : 3*W ≤ loss + u + 1) : W ≤ w + 2*u + 1 := by
  have m := Nat.le_trans (Nat.mul_le_mul_right xs.length price) paid
  rw [Nat.add_mul] at m
  have p := intersections xs k sorted cap
  omega

#print axioms intersections
#print axioms weightBound
end IntervalBits
