import Std

namespace SparsePrep
/- A topological list of arbitrary two-input gates. Index zero
   names the most recent bit in the accumulated list. Legal
   lists only use earlier gates. The agreement theorem also
   holds with a common fixed default for invalid indices. -/
inductive Pin where
  | fixed (b : Bool)
  | literal (index : Nat) (neg : Bool)
  | previous (index : Nat) (neg : Bool)

structure Gate where
  a : Pin
  b : Pin
  table : Bool → Bool → Bool

def read (x : Nat → Bool) (v : List Bool) : Pin → Bool
  | .fixed b => b
  | .literal j neg => x j ^^ neg
  | .previous j neg => v[j]?.getD false ^^ neg

def eval (x : Nat → Bool) : List Gate → List Bool → List Bool
  | [], v => v
  | g :: rest, v =>
    eval x rest (g.table (read x v g.a) (read x v g.b) :: v)

def touched : Pin → List Nat
  | .literal j _ => [j]
  | _ => []

def contacts : List Gate → List Nat
  | [] => []
  | g :: rest => touched g.a ++ touched g.b ++ contacts rest

theorem pinCost (p : Pin) : (touched p).length ≤ 1 := by
  cases p <;> simp [touched]

theorem cost (d : List Gate) : (contacts d).length ≤ 2*d.length := by
  induction d with
  | nil => simp [contacts]
  | cons g rest ih =>
    simp only [contacts, List.length_append, List.length_cons]
    have h := pinCost g.a
    have k := pinCost g.b
    omega

def agree (x y : Nat → Bool) (positions : List Nat) : Prop :=
  ∀ j ∈ positions, x j = y j

theorem samePin {x y : Nat → Bool} (v : List Bool) (p : Pin)
    (h : agree x y (touched p)) : read x v p = read y v p := by
  cases p with
  | literal j neg =>
    have eq := h j (by simp [touched])
    simp [read, eq]
  | _ => rfl

theorem sameDAG {x y : Nat → Bool} (d : List Gate)
    (h : agree x y (contacts d)) (v : List Bool) :
    eval x d v = eval y d v := by
  induction d generalizing v with
  | nil => rfl
  | cons g rest ih =>
    have ha : agree x y (touched g.a) :=
      fun j hj => h j (by simp [contacts, hj])
    have hb : agree x y (touched g.b) :=
      fun j hj => h j (by simp [contacts, hj])
    have hr : agree x y (contacts rest) :=
      fun j hj => h j (by simp [contacts, hj])
    simp only [eval, samePin v g.a ha, samePin v g.b hb]
    exact ih hr _

/-- Signed output taps can be repeated in any order and number. -/
theorem shared {x y : Nat → Bool} (d : List Gate)
    (h : agree x y (contacts d)) (pins : List (Nat × Bool)) :
    pins.map (fun p => read x (eval x d []) (.previous p.1 p.2)) =
    pins.map (fun p => read y (eval y d []) (.previous p.1 p.2)) := by
  simp only [read, sameDAG d h []]

/-- Each tap and constant still occupies one slot. U is the
    direct raw cost inside and outside the contacted positions. -/
theorem slots (L N U outside taps constants err : Nat)
    (paid : U + taps + constants = N)
    (raw : outside ≤ U) (cap : U ≤ 3*L)
    (price : 216*L ≤ 33*N + 32*outside + err) :
    120*L + 32*(U-outside) ≤ 33*N + err ∧
    21*L ≤ 33*(taps + constants) + err := by omega

#print axioms cost
#print axioms sameDAG
#print axioms shared
#print axioms slots
end SparsePrep
