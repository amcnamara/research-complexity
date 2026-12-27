import Std

/- Local certificates for an eight-port replacement and padding of a DNF.
   The graph and spectral premises are external to these calculations. -/
namespace ModelTransfer

def jump (x y : Bool) := (x != y).toNat

def changes (a b c d e f g h : Bool) : Nat :=
  jump a b + jump b c + jump c d + jump d e +
  jump e f + jump f g + jump g h + jump h a

/- Every nonconstant cycle cuts at least twice. Equal colors at antipodes double this. -/
set_option maxRecDepth 8192 in
set_option maxHeartbeats 2000000 in
set_option synthInstance.maxSize 4096 in
theorem port_cut : ∀ a b c d e f g h : Bool,
    ¬ (a = b ∧ a = c ∧ a = d ∧ a = e ∧ a = f ∧ a = g ∧ a = h) →
    2 ≤ changes a b c d e f g h ∧
    (a = e → b = f → c = g → d = h → 4 ≤ changes a b c d e f g h) := by
  decide

/-- s split cells, r rounded vertices, b cells on the smaller rounded side,
    q crossing matching edges before rounding and c after. -/
theorem round_cut {s r b q c u a : Nat}
    (cost : q + 2*s ≤ a) (edits : r ≤ 4*s) (matching : c ≤ q + r)
    (base : 7*b ≤ 20*c) (size : u ≤ 8*b + r) : u ≤ 50*a := by
  omega

/-- The next square order bounds the word length from above.
    No monotonicity of the sequence of edge counts is required. -/
theorem next_length {K m n D : Nat} (below : K < 6*m^2) (ports : m ≤ 2*(D*n)) :
    K < (5*(D*n))^2 := by
  have h := Nat.pow_le_pow_left ports 2
  rw [Nat.mul_pow] at h
  rw [Nat.mul_pow]
  omega

inductive Tree where
  | leaf
  | split (bit : Nat) (lo hi : Tree)

def internal : Tree → Nat
  | .leaf => 0
  | .split _ l r => internal l + internal r + 1

def leaves : Tree → Nat
  | .leaf => 1
  | .split _ l r => leaves l + leaves r

/-- Sum of the indicators of the path guards multiplied by the old term. -/
def count (x : Nat → Bool) (weight : Nat) : Tree → Nat
  | .leaf => weight
  | .split i l r =>
      (if x i then 0 else 1) * count x weight l +
      (if x i then 1 else 0) * count x weight r

theorem leaf_count (t : Tree) : leaves t = internal t + 1 := by
  induction t with
  | leaf => rfl
  | split i l r hl hr => simp only [leaves, internal, hl, hr]; omega

theorem partition (t : Tree) (x : Nat → Bool) (weight : Nat) :
    count x weight t = weight := by
  induction t with
  | leaf => rfl
  | split i l r hl hr => cases hx : x i <;> simp [count, hl, hr, hx]

#print axioms port_cut
#print axioms round_cut
#print axioms next_length
#print axioms leaf_count
#print axioms partition
end ModelTransfer
