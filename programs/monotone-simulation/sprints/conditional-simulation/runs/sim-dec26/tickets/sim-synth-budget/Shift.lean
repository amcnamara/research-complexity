import Std

/-!
A relation on distinct vertices of a simple graph is read symmetrically.
For an irreflexive relation, pairwise adjacency already implies no repeats.
The argument below even works for general relations in the displayed order.
-/

namespace BandShift

abbrev Graph (α : Type) := α → α → Prop
def Has {α : Type} (e : Graph α) (k : Nat) :=
  ∃ l : List α, k ≤ l.length ∧ l.Pairwise e

/-- First add independent spectators, with no edges into the active graph. -/
def base {α β : Type} (e : Graph α) : Graph (α ⊕ β)
  | .inl x, .inl y => e x y
  | _, _ => False

/-- Each subsequent hub is a new vertex. -/
def cone {γ : Type} (e : Graph γ) (allowed : γ → Prop) : Graph (Option γ)
  | none, none => False
  | none, some a | some a, none => allowed a
  | some a, some b => e a b

def Vertex (α β : Type) : Nat → Type
  | 0 => α ⊕ β
  | p+1 => Option (Vertex α β p)

variable {α β γ : Type}

/-- A hub is joined to the core and older hubs. Its spectator edges are arbitrary. -/
def allowed (row : β → Prop) : (p : Nat) → Vertex α β p → Prop
  | 0, .inl _ => True
  | 0, .inr b => row b
  | _+1, none => True
  | p+1, some a => allowed row p a

def pad (e : Graph α) (links : Nat → β → Prop) :
    (p : Nat) → Graph (Vertex α β p)
  | 0 => base e
  | p+1 => cone (pad e links p) (allowed (links p) p)

private theorem full (l : List (Option γ)) (h : none ∉ l) :
    (l.filterMap id).length = l.length := by
  induction l with
  | nil => rfl
  | cons a l ih =>
    cases a with
    | none => simp at h
    | some x => simp_all

private theorem dropHub {e : Graph γ} {ok : γ → Prop} {k : Nat}
    (h : Has (cone e ok) (k+1)) : Has e k := by
  obtain ⟨l, hlen, pairs⟩ := h
  refine ⟨l.filterMap id, ?_, ?_⟩
  · suffices l.length ≤ (l.filterMap id).length + 1 by omega
    clear hlen
    induction l with
    | nil => simp
    | cons a l ih =>
      obtain ⟨head, tail⟩ := List.pairwise_cons.mp pairs
      cases a with
      | none =>
        have hn : none ∉ l := fun mem => head none mem
        simp [full l hn]
      | some x =>
        have := ih tail
        simp only [List.length_cons, List.filterMap_cons, id_eq]
        omega
  · apply pairs.filterMap id
    intro a b edge x hx y hy
    cases a <;> cases b <;> simp_all [cone]

private theorem down (e : Graph α) (links : Nat → β → Prop)
    (a : α) (k p : Nat) (h : Has (pad e links p) (k+p)) : Has e k := by
  induction p with
  | zero =>
    obtain ⟨l, len, pairs⟩ := h
    change List (α ⊕ β) at l
    let f : α ⊕ β → α := Sum.elim id (fun _ => a)
    refine ⟨l.map f, by simpa using len, List.pairwise_map.mpr ?_⟩
    change l.Pairwise (base e) at pairs
    apply pairs.imp
    intro x y edge
    cases x <;> cases y <;> simp_all [base, f]
  | succ p ih =>
    exact ih (dropHub h)

private theorem up (e : Graph α) (links : Nat → β → Prop)
    (k p : Nat) (h : Has e k) :
    ∃ l : List (Vertex α β p), k+p ≤ l.length ∧ l.Pairwise (pad e links p) ∧
      ∀ row : β → Prop, ∀ x ∈ l, allowed row p x := by
  induction p with
  | zero =>
    obtain ⟨l, len, pairs⟩ := h
    refine ⟨l.map Sum.inl, by simpa, List.pairwise_map.mpr pairs, ?_⟩
    intro row x mem
    obtain ⟨y, _, rfl⟩ := List.mem_map.mp mem
    trivial
  | succ p ih =>
    obtain ⟨l, len, pairs, allRows⟩ := ih
    refine ⟨none :: l.map some, by simp [← Nat.add_assoc, len], List.pairwise_cons.mpr ⟨?_, ?_⟩, ?_⟩
    · intro x mem
      obtain ⟨y, hy, rfl⟩ := List.mem_map.mp mem
      exact allRows (links p) y hy
    · exact List.pairwise_map.mpr pairs
    · intro row x mem
      rcases List.mem_cons.mp mem with rfl | mem
      · trivial
      · obtain ⟨y, hy, rfl⟩ := List.mem_map.mp mem
        exact allRows row y hy

/-- Adding p universal core neighbours preserves the answer for every fill. -/
theorem padded_iff (e : Graph α) (links : Nat → β → Prop)
    (a : α) (k p : Nat) : Has (pad e links p) (k+p) ↔ Has e k := by
  refine ⟨down e links a k p, fun h => ?_⟩
  obtain ⟨l, len, pairs, _⟩ := up e links k p h
  exact ⟨l, len, pairs⟩

def hubs (v r : Nat) := (v+1)/2 - (r+1)/2

-- Twice the number of unordered pairs, avoiding division in the estimates.
def twice (v : Nat) := v * (v-1)

private theorem fraction (v x : Nat) (h : 5*x ≤ 3*v) :
    25 * twice x ≤ 9 * twice v := by
  have h' : 5*(x-1) ≤ 3*(v-1) := by omega
  calc
    25 * twice x = (5*x)*(5*(x-1)) := by
      change 5*5*(x*(x-1)) = _
      ac_rfl
    _ ≤ (3*v)*(3*(v-1)) := Nat.mul_le_mul h h'
    _ = 9 * twice v := by
      change _ = 3*3*(v*(v-1))
      ac_rfl

theorem edge_room (v r : Nat) (hv : 24 ≤ v) (hr : 8*r ≤ v) :
    r + hubs v r ≤ v ∧ (r+1)/2 + hubs v r = (v+1)/2 ∧
    8 * twice (hubs v r + r) ≤ 3 * twice v ∧
    8 * twice (v - hubs v r) ≤ 3 * twice v := by
  have l := fraction v (hubs v r + r) (by unfold hubs; omega)
  have t := fraction v (v - hubs v r) (by unfold hubs; omega)
  refine ⟨by unfold hubs; omega, by unfold hubs; omega, ?_, ?_⟩ <;> omega

/-- A common positive answer on a nested sequence of fillings. Only the
    lower yes promises and upper no promises are required. -/
theorem sandwich {X : Type} (w : X → Nat) (f : X → Prop) (g : X → Nat → Prop)
    (m baseCost free lo hi : Nat) (bound : ∀ x, w x ≤ m)
    (small : baseCost + m ≤ lo) (large : hi ≤ baseCost + free)
    (mono : ∀ x i j, i ≤ j → j ≤ free → g x i → g x j)
    (yes : ∀ x i, i ≤ free → baseCost + w x + i = lo → f x → g x i)
    (no : ∀ x i, i ≤ free → baseCost + w x + i = hi → g x i → f x)
    (x : X) (j : Nat) (lower : lo ≤ baseCost + w x + j)
    (upper : baseCost + w x + j ≤ hi) :
    g x j ↔ f x := by
  have := bound x
  let i := lo - (baseCost + w x)
  let k := hi - (baseCost + w x)
  constructor
  · intro gj
    apply no x k (by omega) (by omega)
    exact mono x j k (by omega) (by omega) gj
  · intro fx
    apply mono x i j (by omega) (by omega)
    exact yes x i (by omega) (by omega) fx

/-- One fill works for every input in the requested smaller weight block. -/
theorem fixed_fill (m baseCost free lo hi a y : Nat)
    (small : baseCost + m ≤ lo) (large : hi ≤ baseCost + free)
    (ord : lo ≤ hi) (lengthBound : a ≤ m)
    (low : a ≤ y) (high : y ≤ a + (hi - lo)) :
    let j := lo - baseCost - a
    j ≤ free ∧ lo ≤ baseCost + y + j ∧ baseCost + y + j ≤ hi := by
  dsimp
  omega

/-- A positive clipped shift of the number of ignored ones. -/
def shift (free s a t : Nat) := min free (s + t - a)

theorem monotone_shift (free s a t u : Nat) (htu : t ≤ u) :
    shift free s a t ≤ shift free s a u := by
  unfold shift
  omega

theorem inside (p free s a d y t : Nat)
    (small : y ≤ p) (left : p ≤ s) (right : s+d ≤ free+1)
    (lo : a ≤ y+t) (hi : y+t < a+d) :
    s ≤ y + shift free s a t ∧ y + shift free s a t < s+d := by
  unfold shift
  omega

theorem slot_limit (m d slots : Nat) (pos : 0 < d) :
    slots < (m+d-1)/d ↔ slots*d < m := by
  rw [Nat.lt_div_iff_mul_lt pos]
  omega

-- The triangular interval at which the K3 root has exactly v vertices.
theorem triangular_window (v : Nat) (hv : 0 < v) :
    twice (4*v) < 16*v*v ∧ 16*v*v < twice (4*v+1) ∧
    twice (4*v+4) < 16*(v+1)*(v+1) ∧ 16*(v+1)*(v+1) ≤ twice (4*v+5) := by
  have sq := Nat.mul_pos hv hv
  unfold twice
  rw [show 4*v+4-1 = 4*v+3 by omega, show 4*v+5-1 = 4*v+4 by omega]
  simp only [Nat.add_sub_cancel, Nat.mul_sub, Nat.add_mul, Nat.mul_add, Nat.mul_one,
    Nat.one_mul, Nat.mul_assoc, Nat.mul_left_comm v 4 v, Nat.mul_left_comm v 3 v]
  omega

#print axioms triangular_window
#print axioms padded_iff
#print axioms edge_room
#print axioms sandwich
#print axioms fixed_fill
#print axioms monotone_shift
#print axioms inside
#print axioms slot_limit
end BandShift
