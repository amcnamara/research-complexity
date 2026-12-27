import Std

/-!
Equations (11)-(13) in branching.md. One layer lists the occupied child
counts of occupied prefixes, including unary prefixes. For a forest, one
can concatenate the layer lists of all seams at the same depth.
-/
namespace LabelTree

def valid : Nat → Nat → List (List Nat) → Prop
  | n, w, [] => n = w
  | n, w, xs :: rest =>
    xs.length = n ∧ (∀ x ∈ xs, 0 < x) ∧ valid xs.sum w rest

def active (b : Nat) (xs : List Nat) : Nat :=
  (xs.filter fun x => decide (b < x)).length

def flags (b : Nat) (layers : List (List Nat)) : List Bool :=
  layers.flatten.map fun x => decide (b < x)

def count (xs : List Bool) := (xs.filter id).length

theorem count_cons (b : Nat) (xs : List Nat) (rest : List (List Nat)) :
    count (flags b (xs :: rest)) = active b xs + count (flags b rest) := by
  simp [count, flags, active, List.filter_map]
  rfl

theorem one_price (b : Nat) (xs : List Nat) (pos : ∀ x ∈ xs, 0 < x) :
    xs.length + b * active b xs ≤ xs.sum := by
  induction xs with
  | nil => simp [active]
  | cons x xs ih =>
    obtain ⟨hx, hxs⟩ := List.forall_mem_cons.mp pos
    specialize ih hxs
    by_cases h : b < x <;>
      simp [active, h, Nat.mul_add] at ih ⊢ <;> omega

theorem price (b n w : Nat) (ls : List (List Nat)) (tree : valid n w ls) :
    n + b * count (flags b ls) ≤ w := by
  induction ls generalizing n with
  | nil =>
    change n = w at tree
    simp [flags, count, tree]
  | cons xs rest ih =>
    obtain ⟨hn, pos, ht⟩ := tree
    have h := one_price b xs pos
    specialize ih _ ht
    rw [count_cons, Nat.mul_add]
    omega

theorem one_width (b : Nat) (xs : List Nat) (ok : active b xs = 0) :
    xs.sum ≤ xs.length * b := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    by_cases h : b < x
    · simp [active, h] at ok
    · have h0 : active b xs = 0 := by simpa [active, h] using ok
      specialize ih h0
      rw [List.sum_cons, List.length_cons, Nat.add_mul, Nat.one_mul]
      omega

theorem capacity (b n w : Nat) (ls : List (List Nat)) (tree : valid n w ls)
    (ok : count (flags b ls) = 0) : w ≤ n * b ^ ls.length := by
  induction ls generalizing n with
  | nil =>
    change n = w at tree
    simp [tree]
  | cons xs rest ih =>
    obtain ⟨hn, _, ht⟩ := tree
    rw [count_cons] at ok
    have small := one_width b xs (by omega)
    rw [hn] at small
    calc
      w ≤ xs.sum * b ^ rest.length := ih _ ht (by omega)
      _ ≤ (n * b) * b ^ rest.length := Nat.mul_le_mul_right _ small
      _ = n * b ^ (xs :: rest).length := by
        rw [List.length_cons, Nat.pow_succ, Nat.mul_assoc, Nat.mul_comm b]

-- Enumerate subsets of at most j prefixes. Skipping the next prefix leaves
-- the budget unchanged. Selecting it costs one and multiplies by its flag.
def truncated : List Bool → Nat → Bool
  | [], _ => true
  | _ :: xs, 0 => truncated xs 0
  | x :: xs, j+1 => truncated xs (j+1) ^^ (x && truncated xs j)

theorem exactSum (xs : List Bool) (j : Nat) (enough : count xs ≤ j) :
    truncated xs j = decide (count xs = 0) := by
  induction xs generalizing j with
  | nil => simp [count, truncated]
  | cons x xs ih =>
    cases x
    · have he : count (false :: xs) = count xs := by simp [count]
      rw [he] at enough ⊢
      cases j <;> simp [truncated, ih _ enough]
    · have he : count (true :: xs) = count xs+1 := by simp [count]
      rw [he] at enough ⊢
      cases j with
      | zero => omega
      | succ j =>
        rw [truncated, ih _ (by omega), ih j (by omega)]
        simp

theorem seam (b w h : Nat) (ls : List (List Nat)) (tree : valid 1 w ls)
    (hb : 0 < b) (budget : w ≤ h+1) :
    (w = 1 → truncated (flags b ls) (h / b) = true) ∧
    (b ^ ls.length < w → truncated (flags b ls) (h / b) = false) := by
  have bound := price b 1 w ls tree
  have fit : count (flags b ls) ≤ h / b := by
    rw [Nat.le_div_iff_mul_le hb, Nat.mul_comm]
    omega
  rw [exactSum _ _ fit]
  constructor
  · intro hw
    by_cases hc : count (flags b ls) = 0
    · simp [hc]
    · have := Nat.mul_pos hb (Nat.pos_of_ne_zero hc)
      omega
  · intro hw
    have he : count (flags b ls) ≠ 0 := by
      intro hc
      have hh := capacity b 1 w ls tree hc
      omega
    simp [he]

-- Low test of (13). For each next symbol skip B, put it only in B,
-- or put it in both B and E. In the first two cases occupation would
-- violate C ⊆ E, hence the factor !x. Inclusion in B costs one.
def childMasks : List Bool → Nat → Bool
  | [], _ => true
  | x :: xs, 0 => !x && childMasks xs 0
  | x :: xs, j+1 => (!x && childMasks xs (j+1)) ^^
                    (!x && childMasks xs j) ^^ childMasks xs j

theorem localTest (xs : List Bool) (b : Nat) :
    (true ^^ childMasks xs b) = decide (b < count xs) := by
  suffices low : ∀ (s : List Bool) (j : Nat), childMasks s j = decide (count s ≤ j) by
    rw [low]
    by_cases h : b < count xs
    · simp [h, Nat.not_le.mpr h]
    · simp [h, Nat.le_of_not_gt h]
  intro s
  induction s with
  | nil => intro j; simp [childMasks, count]
  | cons x s ih =>
    intro j
    cases x <;> cases j <;> simp [childMasks, ih, count, Bool.xor_assoc]

structure Seam where
  leaves : Nat
  layers : List (List Nat)
  tree : valid 1 leaves layers

def allFlags (b : Nat) (ts : List Seam) := ts.flatMap (fun s => flags b s.layers)

theorem forestPrice (b : Nat) (ts : List Seam) :
    b * count (allFlags b ts) ≤ (ts.map fun s => s.leaves-1).sum := by
  induction ts with
  | nil => simp [count, allFlags]
  | cons s ts ih =>
    have ht := price b _ _ _ s.tree
    have add : count (allFlags b (s :: ts)) =
        count (flags b s.layers) + count (allFlags b ts) := by
      simp [count, allFlags]
    rw [add, Nat.mul_add, List.map_cons, List.sum_cons]
    omega

theorem noViolations (b : Nat) (ts : List Seam) :
    count (allFlags b ts) = 0 ↔ ∀ s ∈ ts, count (flags b s.layers) = 0 := by
  induction ts with
  | nil => simp [count, allFlags]
  | cons s ts ih =>
    have add : count (allFlags b (s :: ts)) =
        count (flags b s.layers) + count (allFlags b ts) := by
      simp [count, allFlags]
    rw [add, Nat.add_eq_zero_iff, ih, List.forall_mem_cons]

theorem joint (b k h : Nat) (ts : List Seam) (hb : 0 < b)
    (cap : ∀ s ∈ ts, b ^ s.layers.length ≤ k)
    (budget : (ts.map fun s => s.leaves-1).sum ≤ h) :
    ((∀ s ∈ ts, s.leaves = 1) → truncated (allFlags b ts) (h/b) = true) ∧
    ((∃ s ∈ ts, k < s.leaves) → truncated (allFlags b ts) (h/b) = false) := by
  have fit : count (allFlags b ts) ≤ h / b := by
    rw [Nat.le_div_iff_mul_le hb, Nat.mul_comm]
    exact Nat.le_trans (forestPrice b ts) budget
  rw [exactSum _ _ fit]
  constructor
  · intro single
    apply decide_eq_true
    rw [noViolations]
    intro s hs
    have bound := price b _ _ _ s.tree
    rw [single s hs] at bound
    by_cases h : count (flags b s.layers) = 0
    · exact h
    · have := Nat.mul_pos hb (Nat.pos_of_ne_zero h)
      omega
  · rintro ⟨s, hs, large⟩
    apply decide_eq_false
    rw [noViolations]
    intro ok
    have hc := capacity b _ _ _ s.tree (ok s hs)
    have := cap s hs
    omega

#print axioms joint
#print axioms localTest
#print axioms price
#print axioms capacity
#print axioms exactSum
#print axioms seam
end LabelTree
