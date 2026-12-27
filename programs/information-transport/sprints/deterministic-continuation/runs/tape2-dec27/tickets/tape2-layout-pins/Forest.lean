import Std

namespace PinBank

variable {V : Type} [DecidableEq V]

abbrev Edge (α : Type) := α × α × Bool

def fresh (u : V) (es : List (Edge V)) :=
  ∀ e ∈ es, e.1 ≠ u ∧ e.2.1 ≠ u

/-- A forest written in leaf-removal order, with the leaf listed first. -/
inductive Peels : List (Edge V) → Prop
  | nil : Peels []
  | leaf {u v b es} : u ≠ v → fresh u es → Peels es → Peels ((u,v,b)::es)

def flip (u : V) (f : V → Bool) (v : V) := if v = u then !(f v) else f v

def fits (f : V → Bool) : List (Edge V) → Bool
  | [] => true
  | (u,v,b)::es => ((f u ^^ f v) == b) && fits f es

theorem preserve (u : V) (es : List (Edge V)) (f : V → Bool) (h : fresh u es) :
    fits (flip u f) es = fits f es := by
  induction es with
  | nil => rfl
  | cons e es ih =>
    obtain ⟨a,b,c⟩ := e
    have both := h (a,b,c) (by simp)
    have smaller : fresh u es := by
      intro e he
      exact h e (by simp [he])
    rw [fits, fits, ih smaller]
    change a ≠ u ∧ b ≠ u at both
    simp [flip, both]

def count (es : List (Edge V)) (fs : List (V → Bool)) :=
  (fs.filter (fun f => fits f es)).length

omit [DecidableEq V] in
theorem countCons (es : List (Edge V)) (f : V → Bool) (fs : List (V → Bool)) :
    count es (f::fs) = (if fits f es then 1 else 0) + count es fs := by
  unfold count
  simp only [List.filter_cons]
  cases fits f es <;> simp [Nat.add_comm]

theorem balance (u v : V) (b : Bool) (es : List (Edge V)) (fs : List (V → Bool))
    (ne : u ≠ v) (h : fresh u es) :
    count ((u,v,b)::es) fs + count ((u,v,b)::es) (fs.map (flip u)) = count es fs := by
  induction fs with
  | nil => rfl
  | cons f fs ih =>
    have old := preserve u es f h
    have a : (flip u f u ^^ flip u f v) = !(f u ^^ f v) := by
      simp [flip, Ne.symm ne]
    rw [List.map_cons, countCons, countCons, countCons, fits, fits, old, a]
    cases fits f es <;> cases f u ^^ f v <;> cases b <;> simp <;> omega

/-- Enumerating all vertex labels once satisfies the permutation premise. -/
theorem exactCount (es : List (Edge V)) (fs : List (V → Bool))
    (closed : ∀ u, (fs.map (flip u)).Perm fs)
    (forest : Peels es) :
    2^es.length * count es fs = fs.length := by
  induction forest with
  | nil => simp [count, fits]
  | @leaf u v b es ne h _ ih =>
    have eq : count ((u,v,b)::es) (fs.map (flip u)) = count ((u,v,b)::es) fs :=
      ((closed u).filter _).length_eq
    have one := balance u v b es fs ne h
    rw [eq, ← Nat.two_mul] at one
    rw [List.length_cons, Nat.pow_succ, Nat.mul_assoc, one, ih]

#print axioms preserve
#print axioms exactCount
end PinBank
