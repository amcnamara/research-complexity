import Std

/- The schedule records starts and lengths of pieces. A key consists of
   a color and current vertex. Annotate every edge with its color.
   The same statement works for the reversed list with tail and head exchanged. -/
namespace ColoredTrail

variable {E K : Type} [DecidableEq K]

def queues (key : E → K) (edges : List E) (k : K) :=
  edges.filter (fun e => decide (key e = k))

def valid (key next : E → K) : List (Option K) → K → List E → Prop
  | [], _, [] => True
  | r :: rs, k, e :: es =>
    key e = r.getD k ∧ valid key next rs (next e) es
  | _, _, _ => False

theorem replay (key next : E → K)
    (record : List (Option K)) (k : K) (xs ys : List E)
    (hx : valid key next record k xs) (hy : valid key next record k ys)
    (same : ∀ u, queues key xs u = queues key ys u) : xs = ys := by
  induction record generalizing k xs ys with
  | nil =>
    cases xs <;> cases ys <;> simp_all [valid]
  | cons r rs ih =>
    cases xs with
    | nil => simp [valid] at hx
    | cons x xs =>
      cases ys with
      | nil => simp [valid] at hy
      | cons y ys =>
        obtain ⟨xkey, xt⟩ := hx
        obtain ⟨ykey, yt⟩ := hy
        have hit := same (r.getD k)
        simp [queues, xkey, ykey] at hit
        have eq : x = y := hit.1
        subst y
        have tail : ∀ u, queues key xs u = queues key ys u := by
          intro u
          have h := same u
          by_cases hk : key x = u
          · simpa [queues, hk] using h
          · simpa [queues, hk] using h
        exact congrArg (List.cons x) (ih (next x) xs ys xt yt tail)

variable {V : Type} [DecidableEq V]

def boundary (tail head : E → V) (v : V) : List E → Bool
  | [] => false
  | e :: es => xor (xor (decide (tail e = v)) (decide (head e = v)))
                   (boundary tail head v es)

def path (tail head : E → V) : V → List E → V → Prop
  | u, [], w => u = w
  | u, e :: es, w => tail e = u ∧ path tail head (head e) es w

theorem telescopes (tail head : E → V) (v u w : V) (es : List E)
    (p : path tail head u es w) :
    boundary tail head v es = xor (decide (u = v)) (decide (w = v)) := by
  induction es generalizing u with
  | nil =>
    change u = w at p
    subst u
    simp [boundary]
  | cons e es ih =>
    obtain ⟨start, rest⟩ := p
    rw [boundary, start, ih (head e) rest]
    cases decide (u = v) <;> cases decide (head e = v) <;> cases decide (w = v) <;> rfl

end ColoredTrail

/- At kept vertices the incoming XOR map is causal in a topological order.
   W contains the owners whose unique raw variables are rewritten.
   Outside W the parity contributions form the side record. -/
namespace OwnerChange

variable {V : Type}
abbrev Word (V : Type) := V → Bool

def add (x y : Word V) : Word V := fun i => xor (x i) (y i)
def supported (W y : Word V) := ∀ i, W i = false → y i = false

def causal (time : V → Nat) (A : Word V → Word V) : Prop :=
  ∀ i x y, (∀ j, time j < time i → x j = y j) → A x i = A y i

def raw (W : Word V) (A : Word V → Word V) (y : Word V) : Word V :=
  fun i => if W i then xor (y i) (A y i) else false

def side (W : Word V) (A : Word V → Word V) (y : Word V) : Word V :=
  fun i => if W i then false else A y i

private theorem byTime (time : V → Nat) (x y : Word V)
    (step : ∀ i, (∀ j, time j < time i → x j = y j) → x i = y i) :
    x = y := by
  have h : ∀ n, ∀ i, time i < n → x i = y i := by
    intro n
    induction n with
    | zero => intro i hi; omega
    | succ n ih =>
      intro i hi
      exact step i (fun j hj => ih j (by omega))
  funext i
  exact h (time i + 1) i (by omega)

theorem injective (time : V → Nat) (W : Word V) (A : Word V → Word V)
    (order : causal time A) (y z : Word V)
    (hy : supported W y) (hz : supported W z)
    (eq : raw W A y = raw W A z) : y = z := by
  apply byTime time
  intro i ih
  cases h : W i with
  | false => rw [hy i h, hz i h]
  | true =>
    have same := congrFun eq i
    have ha := order i y z ih
    simp only [raw, h, ↓reduceIte, ha] at same
    cases hg : A z i <;> simpa [hg] using same

/-- d is the actual difference of the two kept vectors for common formal pins. -/
theorem transfer (time : V → Nat) (W : Word V) (A : Word V → Word V)
    (order : causal time A) (linear : ∀ a b, A (add a b) = add (A a) (A b))
    (y z d : Word V) (hy : supported W y) (hz : supported W z)
    (eq : side W A y = side W A z)
    (diff : ∀ i, d i = xor (xor (raw W A y i) (raw W A z i)) (A d i)) :
    d = add y z := by
  apply byTime time
  intro i ih
  rw [diff, order i d (add y z) ih, linear]
  cases h : W i with
  | false =>
    have same := congrFun eq i
    simp [side, h] at same
    simp [raw, h, add, hy i h, hz i h, same]
  | true =>
    simp only [raw, h, ↓reduceIte, add]
    cases y i <;> cases z i <;> cases A y i <;> cases A z i <;> rfl

end OwnerChange

/- Leaves are occurrences. The bit at a node specifies which child must
   supply the assigned occurrence. It can always specify a larger child. -/
namespace LeafAssignment

inductive Tree (X : Type)
  | leaf (x : X)
  | fork (left : Bool) (a b : Tree X)

variable {X : Type}

def leaves : Tree X → List X
  | .leaf x => [x]
  | .fork _ a b => leaves a ++ leaves b

def spare : Tree X → X
  | .leaf x => x
  | .fork left a b => if left then spare b else spare a

def assigned : Tree X → List X
  | .leaf _ => []
  | .fork left a b =>
    (if left then spare a else spare b) :: (assigned a ++ assigned b)

theorem allocation (t : Tree X) :
    (leaves t).Perm (spare t :: assigned t) := by
  induction t with
  | leaf => exact .refl _
  | fork left a b ha hb =>
    rw [leaves, spare, assigned]
    apply (ha.append hb).trans
    cases left
    · exact List.Perm.cons _ List.perm_middle
    · exact List.perm_middle

theorem preference (left : Bool) (a b : Tree X) :
    (if left then spare a else spare b) ∈ leaves (if left then a else b) := by
  cases left
  · exact (allocation b).mem_iff.mpr (by simp)
  · exact (allocation a).mem_iff.mpr (by simp)

theorem distinct (t : Tree X) (h : (leaves t).Nodup) :
    (assigned t).Nodup := by
  exact (List.nodup_cons.mp ((allocation t).nodup_iff.mp h)).2

end LeafAssignment

#print axioms ColoredTrail.replay
#print axioms ColoredTrail.telescopes
#print axioms OwnerChange.injective
#print axioms OwnerChange.transfer
#print axioms LeafAssignment.allocation
#print axioms LeafAssignment.preference
#print axioms LeafAssignment.distinct
