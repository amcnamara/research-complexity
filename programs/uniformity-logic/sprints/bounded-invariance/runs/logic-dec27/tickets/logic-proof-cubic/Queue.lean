import Std

/- One pass checks a selected set of zero-based data positions.
   Each named stream is represented by its final bits and a prefix length.
   Extend an unfinished stream arbitrarily beyond that length. -/
namespace CubicQueue

abbrev Word := Nat → Bool

def piece (pick : Nat → Bool) (x : Word) (i : Nat) : List Bool :=
  if pick i then [x i] else []

def queue (pick : Nat → Bool) (x : Word) (lo hi : Nat) : List Bool :=
  ((List.range' lo (hi - lo)).filter pick).map x

def agrees (pick : Nat → Bool) (x y : Word) (i j : Nat) : Prop :=
  ∀ k, k < i → k < j → pick k = true → x k = y k

-- The first stream advances. Swap the streams to handle the second.
theorem lead (pick : Nat → Bool) (x y : Word) {i j : Nat} (h : j ≤ i) :
    queue pick x j (i+1) = queue pick x j i ++ piece pick x i ∧
    (agrees pick x y (i+1) j ↔ agrees pick x y i j) := by
  constructor
  · unfold queue piece
    rw [show i + 1 - j = i - j + 1 by omega, List.range'_1_concat,
        show j + (i - j) = i by omega]
    cases e : pick i <;> simp [e]
  · unfold agrees
    constructor
    · intro a k p q
      exact a k (by omega) q
    · intro a k p q
      exact a k (by omega) q

theorem catchUp (pick : Nat → Bool) (x y : Word) {i j : Nat} (h : i < j) :
    queue pick y i j = piece pick y i ++ queue pick y (i+1) j ∧
    (agrees pick x y (i+1) j ↔
      agrees pick x y i j ∧ piece pick x i = piece pick y i) := by
  constructor
  · unfold queue piece
    rw [show j - i = j - (i + 1) + 1 by omega, List.range'_succ]
    cases e : pick i <;> simp [e]
  · constructor
    · intro a
      refine ⟨fun k p q => a k (by omega) q, ?_⟩
      unfold piece
      cases e : pick i with
      | false => rfl
      | true => simp [a i (by omega) h e]
    · rintro ⟨a, b⟩ k p q r
      by_cases f : k = i
      · subst k
        simpa [piece, r] using b
      exact a k (by omega) q r

theorem joinPasses (x y : Word) {m r : Nat} (hr : 0 < r)
    (checked : ∀ a, a < r → agrees (fun i => decide (i % r = a)) x y m m) :
    ∀ i, i < m → x i = y i := by
  intro i hi
  exact checked (i % r) (Nat.mod_lt i hr) i hi hi (by simp)

-- l = L(m), t = L(2m), m ≥ 2. Count both directions.
theorem cost {l t : Nat} (small : 3 ≤ t) (mono : l ≤ t) (hl : 2 ≤ l) :
    let r := (l + 3) / 4
    0 < r ∧ 2*r + 1 ≤ t ∧ l^3 + 1 ≤ r * (4*l^2 + 1) := by
  dsimp
  refine ⟨by omega, by omega, ?_⟩
  rw [Nat.mul_add, Nat.mul_one, ← Nat.mul_assoc, Nat.pow_succ, Nat.mul_comm (l^2)]
  have h := Nat.mul_le_mul_right (l^2) (show l ≤ (l + 3) / 4 * 4 by omega)
  omega

#print axioms lead
#print axioms catchUp
#print axioms joinPasses
#print axioms cost
end CubicQueue
