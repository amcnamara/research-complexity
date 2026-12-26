import Std.Tactic

namespace Budget

structure Count where
  base : Nat
  active : Nat
  paid : Nat
  loss : Nat

def valid (v : Count) : Prop :=
  v.base ≤ v.active ∧ v.base + v.paid ≤ v.active + v.loss

def penalty (baseSum activeParent eligible : Nat) : Nat :=
  if baseSum = 0 ∧ 1 ≤ activeParent ∧ activeParent < eligible then 1 else 0

def node (x y z : Count) (j : Nat) : Count :=
  let b := x.base + y.base + z.base
  let a := x.active + y.active + z.active - 1
  ⟨b - 1, a, min j (x.paid + y.paid + z.paid),
   x.loss + y.loss + z.loss + penalty b a j⟩

/-- The data at a node are its three child counts and the size of the
    eligible set. No eligible isolation can pass at active score zero. -/
theorem charge (x y z : Count) (j : Nat)
    (hx : valid x) (hy : valid y) (hz : valid z)
    (zero : x.active + y.active + z.active ≤ 1 → j = 0) :
    valid (node x y z j) := by
  unfold valid at *
  simp only [node, penalty]
  split <;> omega

inductive Tree where
  | leaf (x : Count)
  | gate (x y z : Tree) (j : Nat)

def total : Tree → Count
  | .leaf x => x
  | .gate x y z j => node (total x) (total y) (total z) j

def admissible : Tree → Prop
  | .leaf x => valid x
  | .gate x y z j =>
    admissible x ∧ admissible y ∧ admissible z ∧
    ((total x).active + (total y).active + (total z).active ≤ 1 → j = 0)

theorem bound (t : Tree) (ok : admissible t) : valid (total t) := by
  induction t with
  | leaf x => exact ok
  | gate x y z j a b c =>
    exact charge _ _ _ j (a ok.1) (b ok.2.1) (c ok.2.2.1) ok.2.2.2

/-- A high slot count rules out a full list at a pair or triple.
    The inequalities are scaled by 32 to avoid rounding the omitted sets. -/
theorem slots (m k s a n : Nat)
    (width : a = 2 ∨ a = 3) (positive : 0 < k) (size : k ≤ 2 * s)
    (space : n * (32 * m - k) + 32 * s ≤ 32 * (a * m)) :
    n < a := by
  by_cases h : a ≤ n
  · have v := Nat.mul_le_mul_right (32 * m - k) h
    rcases width with h₂ | h₃
    · rw [h₂] at v space
      omega
    · rw [h₃] at v space
      omega
  · omega

/-- In the full-list case, sparse hits on a minority source plus the
    missing-slot allowance cannot reach the physical threshold. -/
theorem minority (s k hits more extra : Nat)
    (nonzero : 0 < s) (size : k ≤ 2 * s)
    (image : 8 * hits ≤ 5 * s) (mask : 16 * more ≤ s)
    (other : 32 * extra ≤ 3 * k) :
    hits + more + extra < s := by omega

theorem designated (n a : Nat) (width : 2 ≤ a) (pairs : 2 * n ≤ a) :
    n ≤ a - 1 := by omega

/-- Two nonempty availability lists with no unequal cross pair. -/
theorem lists {ι : Type} (f g : ι → Prop)
    (left : ∃ i, f i) (right : ∃ j, g j)
    (noPair : ∀ i j, f i → g j → i = j) :
    ∃ i, (∀ x, f x ↔ x = i) ∧ (∀ y, g y ↔ y = i) := by
  obtain ⟨i, hi⟩ := left
  obtain ⟨j, hj⟩ := right
  have eq := noPair i j hi hj
  subst j
  exact ⟨i, fun x => ⟨fun hx => noPair x i hx hj, fun e => e.symm ▸ hi⟩,
            fun y => ⟨fun hy => (noPair i y hi hy).symm, fun e => e.symm ▸ hj⟩⟩

#print axioms charge
#print axioms bound
#print axioms slots
#print axioms minority
#print axioms designated
#print axioms lists

end Budget
