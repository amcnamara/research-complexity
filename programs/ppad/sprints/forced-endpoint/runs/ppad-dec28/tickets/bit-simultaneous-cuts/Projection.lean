import Mathlib.Data.Nat.Basic

namespace Projection

/-- A nonconstant unary decoder is injective. -/
theorem inject (f : Bool → Bool) {a b : Bool} (h : f a ≠ f b) :
    Function.Injective f := by
  intro x y e
  cases a <;> cases b <;> cases x <;> cases y <;> first
    | rfl
    | exact (h rfl).elim
    | exact (h e).elim
    | exact (h e.symm).elim

/-- After choosing which leg to project, x is the projected literal.
    At k = 0 the merge alone gives the answer. The third enable is
    allowed *both* that merge and the chosen leg. The enable of x can
    depend arbitrarily on y. Killing the sole entry must erase x. -/
theorem noPair (gate : Bool → Bool) (join aux out : Bool → Bool → Bool)
    (blocked : ∀ y, gate y = false → join false y = join true y)
    (off : ∀ x y, out (join x y) false = x)
    (onTest : ∀ x y, out (join x y) (aux (x && gate y) (join x y)) = (x && y)) :
    False := by
  have differs (y : Bool) :
      out (join false y) false ≠ out (join true y) false := by
    rw [off, off]
    decide
  have openGate (y : Bool) : gate y = true := by
    cases h : gate y with
    | true => rfl
    | false => exact (differs y (congrArg (fun b => out b false) (blocked y h))).elim
  have same : join true false = join true true :=
    inject (fun z => out z false) (differs false) ((off true false).trans (off true true).symm)
  have l := onTest true false
  have r := onTest true true
  rw [same, openGate] at l
  rw [openGate] at r
  exact Bool.false_ne_true (l.symm.trans r)

/-- Three distinct outside subtrees cannot all feed just two
    enable ports when each port has a single possible subtree. -/
theorem onlyTwo {α : Type} (a b c first second : α)
    (ab : a ≠ b) (ac : a ≠ c) (bc : b ≠ c)
    (ha : a = first ∨ a = second)
    (hb : b = first ∨ b = second)
    (hc : c = first ∨ c = second) : False := by
  rcases ha with rfl|rfl <;> rcases hb with rfl|rfl <;>
    rcases hc with rfl|rfl <;> first
      | exact ab rfl
      | exact ac rfl
      | exact bc rfl

/-- Collapse the unary vertices of a first-stop tree. -/
inductive Tree
  | leaf
  | fork (a b : Tree)

def size : Tree → ℕ
  | .leaf => 1
  | .fork a b => size a + size b

/-- Each fork has two ports. One must be available for each later
    group and for each sibling subtree above this fork. -/
def fits : Tree → ℕ → Prop
  | .leaf, _ => True
  | .fork a b, l => l ≤ 2 ∧ fits a (l+1) ∧ fits b (l+1)

def capacity : ℕ → ℕ
  | 0 => 8
  | 1 => 4
  | 2 => 2
  | _ => 1

theorem cap (t : Tree) (l : ℕ) (h : fits t l) :
    size t ≤ capacity l := by
  induction t generalizing l with
  | leaf =>
    match l with
    | 0 | 1 | 2 | _+3 => simp [size, capacity]
  | fork a b ha hb =>
    obtain ⟨le, hl, hr⟩ := h
    have ca := ha (l+1) hl
    have cb := hb (l+1) hr
    have twice : 2 * capacity (l+1) = capacity l := by
      match l with
      | 0 | 1 | 2 => rfl
      | _+3 => omega
    simp only [size]
    omega

/-- Order components latest first. -/
def legal : List Tree → ℕ → Prop
  | [], _ => True
  | t::ts, l => fits t l ∧ legal ts (l+1)

def slack : ℕ → ℕ
  | 0 => 11
  | 1 => 4
  | 2 => 1
  | _ => 0

theorem step (l : ℕ) : capacity l + slack (l+1) = 1 + slack l := by
  match l with
  | 0 | 1 | 2 | _+3 => rfl

theorem count (ts : List Tree) (l : ℕ) (ok : legal ts l) :
    (ts.map size).sum ≤ ts.length + slack l := by
  induction ts generalizing l with
  | nil => simp
  | cons t ts ih =>
    have := cap t l ok.1
    have := ih (l+1) ok.2
    have := step l
    simp only [List.map_cons, List.sum_cons, List.length_cons]
    omega

theorem markers (ports internal gates producers extra : ℕ)
    (mark : extra = producers - 1)
    (wires : producers ≤ ports)
    (conn : gates ≤ internal + 1) (bin : internal + ports ≤ 2*gates) :
    extra ≤ gates := by omega

theorem unrestricted (ts : List Tree) (ok : legal ts 0)
    (n g h b d : ℕ)
    (removed : 6*n + (ts.map size).sum + h + b ≤ g + 3*(ts.map size).sum)
    (ports : (ts.map size).sum + h + d ≤ 2*h + 1)
    (groups : ts.length ≤ d + 1 + b) : 6*n ≤ g + 13 := by
  have c := count ts 0 ok
  simp only [slack] at c
  omega

#print axioms inject
#print axioms noPair
#print axioms onlyTwo
#print axioms cap
#print axioms step
#print axioms count
#print axioms markers
#print axioms unrestricted

end Projection
