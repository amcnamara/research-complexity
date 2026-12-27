import Std

namespace CappedTransfer

/-- The square of a list uses all ordered pairs, including its diagonal. -/
def rows (xs ys : List Nat) := xs.flatMap fun i => ys.map fun j => (i, j)

theorem memRows (xs ys : List Nat) (i j : Nat) :
    (i, j) ∈ rows xs ys ↔ i ∈ xs ∧ j ∈ ys := by
  simp [rows, List.mem_flatMap]

theorem lengthRows (xs ys : List Nat) :
    (rows xs ys).length = xs.length * ys.length := by
  induction xs with
  | nil => simp [rows]
  | cons i xs ih =>
    change ((ys.map fun j => (i, j)) ++ rows xs ys).length = (xs.length+1)*ys.length
    rw [List.length_append, List.length_map, ih, Nat.succ_mul, Nat.add_comm]

theorem noDuplicates (xs ys : List Nat) (hx : xs.Nodup) (hy : ys.Nodup) :
    (rows xs ys).Nodup := by
  induction xs with
  | nil => simp [rows]
  | cons i xs ih =>
    obtain ⟨fresh, tail⟩ := List.nodup_cons.mp hx
    change ((ys.map fun j => (i, j)) ++ rows xs ys).Pairwise (· ≠ ·)
    refine List.pairwise_append.mpr ⟨List.pairwise_map.mpr ?_, ih tail, ?_⟩
    · apply List.Pairwise.imp _ hy
      intro a b hab eq
      exact hab (congrArg Prod.snd eq)
    · intro a ha b hb eq
      obtain ⟨j, _, rfl⟩ := List.mem_map.mp ha
      subst b
      exact fresh ((memRows xs ys i j).mp hb).1

/-- The positive first-to-first and successor-to-successor matching,
    written recursively on the two remaining suffixes. -/
def covered {α β : Type} (xs : List α) (ys : List β) :=
  (xs.zip ys).map Prod.fst = xs

theorem coveredIff {α β : Type} (xs : List α) (ys : List β) :
    covered xs ys ↔ xs.length ≤ ys.length := by
  induction xs generalizing ys with
  | nil => simp [covered]
  | cons x xs ih =>
    cases ys with
    | nil => simp [covered]
    | cons y ys => simp [covered, ← ih]

/-- Includes empty neighborhoods, for which no first pair exists. -/
theorem degree (neighbors domain : List Nat) :
    covered (rows neighbors neighbors) domain ↔ neighbors.length^2 ≤ domain.length := by
  rw [coveredIff, lengthRows, Nat.pow_two]

def lower (d a : Nat) := (2^(d+2*a)-1)^2

theorem lowerIncreasing (d a b : Nat) (lt : a < b) :
    lower d a < lower d b := by
  have large : 2^(d+2*a) < 2^(d+2*b) := Nat.pow_lt_pow_of_lt (by decide) (by omega)
  have pos : 0 < 2^(d+2*a) := Nat.pow_pos (by decide)
  exact Nat.pow_lt_pow_left (by omega : 2^(d+2*a)-1 < 2^(d+2*b)-1) (by decide)

/-- Any upper endpoint strictly above each lower square gives the same
    inclusive answers at those squares. The graph lemma supplies both bounds. -/
theorem atLower (d a : Nat) (ha : 0 < a) (graph accepts : Nat → Prop)
    (persistent : ∀ i j, i ≤ j → accepts i → accepts j)
    (upper : Nat → Nat) (nonempty : ∀ b, 0 < b → lower d b < upper b)
    (spectrum : ∀ n, graph n ↔
      ∃ b, 0 < b ∧ lower d b ≤ n ∧ n < upper b ∧ accepts (2^b-1)) :
    (∃ n, 0 < n ∧ n ≤ lower d a ∧ graph n) ↔ accepts (2^a-1) := by
  constructor
  · rintro ⟨n, _, small, ok⟩
    obtain ⟨b, _, lo, _, yes⟩ := (spectrum n).mp ok
    have le : b ≤ a := Nat.le_of_not_lt fun h =>
      (Nat.not_lt_of_ge (Nat.le_trans lo small)) (lowerIncreasing d a b h)
    exact persistent _ _ (Nat.sub_le_sub_right (Nat.pow_le_pow_right (by decide) le) 1) yes
  · intro yes
    have pos := lowerIncreasing d 0 a ha
    exact ⟨lower d a, by omega, Nat.le_refl _,
      (spectrum _).mpr ⟨a, ha, Nat.le_refl _, nonempty a ha, yes⟩⟩

#print axioms memRows
#print axioms noDuplicates
#print axioms degree
#print axioms atLower

end CappedTransfer
