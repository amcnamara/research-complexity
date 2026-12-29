import Std

/-! Local checks used in the quadratic-pool construction.
A trace is indexed by wire positions. A prefix is any set of positions.
Each non-input position present at a destination must be written from
earlier positions present at the opposite end of the mutual pair. -/
namespace GridSlots

abbrev Triple := Bool × Bool × Bool
def update (e : Bool) (t : Triple) : Triple := (e, t.1 && !t.2.2, t.2.1)

theorem guard : ∀ (e f : Bool) (t : Triple),
    update f (update e t) = t ↔
      e = false ∧ f = false ∧ t = (false, false, false) := by
  rintro e f ⟨a, b, c⟩
  cases e <;> cases f <;> cases a <;> cases b <;> cases c <;> decide

-- The actual two wires seen by an ordinary pair test store shifted bits
-- if active and zero otherwise. The expression below specifies that data,
-- without requiring the output table to read an activity bit as well.
def stored (active b origin : Bool) : Bool := active && (b ^^ origin)

theorem pairTest : ∀ a r c r₀ c₀ : Bool, (r₀ && c₀) = false →
    ((stored a r r₀ ^^ r₀) && (stored a c c₀ ^^ c₀)) = (a && r && c) := by
  decide

-- At the root the two origin bits would both be true. The shifted root
-- wire and activity suffice in this case.
theorem rootTest : ∀ a z : Bool, (a && !(stored a z true)) = (a && z) := by
  decide

variable {I : Type}

structure Circuit (I : Type) where
  depth : I → Nat
  left : I → I
  right : I → I
  op : I → Bool → Bool → Bool
  lowerL : ∀ i, 0 < depth i → depth (left i) < depth i
  lowerR : ∀ i, 0 < depth i → depth (right i) < depth i

def writes (C : Circuit I) (src dst : I → Prop) (a b : I → Bool) : Prop :=
  ∀ i, dst i → 0 < C.depth i →
    src (C.left i) ∧ src (C.right i) ∧
      b i = C.op i (a (C.left i)) (a (C.right i))

-- No initial correctness of either bank is assumed above depth zero.
-- W is the true trace for the common inputs, using the shifted tables.
theorem exactPair (C : Circuit I) (A B : I → Prop) (a b W : I → Bool)
    (correct : ∀ i, 0 < C.depth i → W i = C.op i (W (C.left i)) (W (C.right i)))
    (baseA : ∀ i, A i → C.depth i = 0 → a i = W i)
    (baseB : ∀ i, B i → C.depth i = 0 → b i = W i)
    (fwd : writes C A B a b) (back : writes C B A b a) :
    ∀ i, (A i → a i = W i) ∧ (B i → b i = W i) := by
  have aux : ∀ n i, C.depth i ≤ n → (A i → a i = W i) ∧ (B i → b i = W i) := by
    intro n
    induction n with
    | zero =>
      intro i hi
      exact ⟨fun h => baseA i h (by omega), fun h => baseB i h (by omega)⟩
    | succ n ih =>
      intro i hi
      by_cases hz : C.depth i = 0
      · exact ⟨fun h => baseA i h hz, fun h => baseB i h hz⟩
      have hp : 0 < C.depth i := by omega
      have l := ih (C.left i) (Nat.le_of_lt_succ (Nat.lt_of_lt_of_le (C.lowerL i hp) hi))
      have r := ih (C.right i) (Nat.le_of_lt_succ (Nat.lt_of_lt_of_le (C.lowerR i hp) hi))
      constructor
      · intro h
        obtain ⟨hl, hr, eq⟩ := back i h hp
        rw [eq, l.2 hl, r.2 hr, ← correct i hp]
      · intro h
        obtain ⟨hl, hr, eq⟩ := fwd i h hp
        rw [eq, l.1 hl, r.1 hr, ← correct i hp]
  exact fun i => aux _ i (Nat.le_refl _)

-- A gate is either fixed as a function of the hub, or constant across
-- hubs for each description. XOR with the trace at the root removes the
-- latter type of dependence, point by point.
theorem sameName {D H : Type} (trace : D → H → I → Bool) (root : H)
    (layout : ∀ i, (∀ d e h, trace d h i = trace e h i) ∨
                    (∀ d h, trace d h i = trace d root i)) (d e : D) (x : H) :
    (fun i => trace d x i ^^ trace d root i) =
      (fun i => trace e x i ^^ trace e root i) := by
  funext i
  rcases layout i with h | h
  · rw [h d e x, h d e root]
  · simp [h d x, h e x]

#print axioms guard
#print axioms pairTest
#print axioms rootTest
#print axioms exactPair
#print axioms sameName
end GridSlots
