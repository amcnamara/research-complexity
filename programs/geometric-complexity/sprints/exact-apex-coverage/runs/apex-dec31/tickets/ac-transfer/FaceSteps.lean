import Std

/-!
Gate accounting for successive faces, using coordinate ranges.
Each natural number is a physical wire position in a topological listing.
Free inputs can also pad the listing. The list of live positions contains
only maxima. Earlier strict maxima are references to one of their children.
The geometric realization of these ranges is described in faces.md.
-/
namespace ApexTransfer

inductive Op
  | input
  | plus (left right : Nat)
  | hull (left right : Nat)

structure Span where
  lo : Nat
  hi : Nat

def Span.plus (x y : Span) : Span := ⟨x.lo + y.lo, x.hi + y.hi⟩
def Span.hull (x y : Span) : Span := ⟨min x.lo y.lo, max x.hi y.hi⟩

abbrev Graph := Nat → Op
abbrev Ranges := Nat → Span

/-- The local range rules after all preceding restrictions.
    A reference may point to either child. No tree or fan-out condition. -/
def Fits (op : Graph) (r : Ranges) (live : List Nat) : Prop :=
  ∀ g, match op g with
  | .input => (r g).lo = (r g).hi
  | .plus a b => a < g ∧ b < g ∧ r g = (r a).plus (r b)
  | .hull a b => a < g ∧ b < g ∧
      (if g ∈ live then r g = (r a).hull (r b) else r g = r a ∨ r g = r b)

/-- At a minimum face exactly the equal-minimum comparisons are retained. -/
def tied (op : Graph) (r : Ranges) (g : Nat) : Bool :=
  match op g with
  | .hull a b => (r a).lo == (r b).lo
  | _ => true

theorem constant_if_all_tied {op : Graph} {r : Ranges} {live : List Nat}
    (rules : Fits op r live) (ties : ∀ g ∈ live, tied op r g = true)
    (v : Nat) : (r v).lo = (r v).hi := by
  induction v using Nat.strongRecOn with
  | ind g ih =>
    have step := rules g
    cases eq : op g with
    | input => simpa only [eq] using step
    | plus a b =>
      simp only [eq] at step
      obtain ⟨ha, hb, h⟩ := step
      simp only [h, Span.plus, ih a ha, ih b hb]
    | hull a b =>
      simp only [eq] at step
      obtain ⟨ha, hb, h⟩ := step
      split at h
      · rename_i mem
        have same : (r a).lo = (r b).lo := by
          simpa only [tied, eq, beq_iff_eq] using ties g mem
        simp only [h, Span.hull, ← ih a ha, ← ih b hb, same, Nat.min_self, Nat.max_self]
      · rcases h with h | h
        · rw [h, ih a ha]
        · rw [h, ih b hb]

theorem lose_one {op : Graph} {r : Ranges} {live : List Nat} {v : Nat}
    (rules : Fits op r live) (varies : (r v).lo < (r v).hi) :
    (live.filter (tied op r)).length < live.length := by
  have sub := List.filter_sublist (p := tied op r) (l := live)
  apply Nat.lt_of_le_of_ne sub.length_le
  intro equal
  have ties := List.filter_eq_self.mp (sub.eq_of_length equal)
  exact Nat.ne_of_lt varies (constant_if_all_tied rules ties v)

def retained (op : Graph) (r : Nat → Ranges) (ids : List Nat) : Nat → List Nat
  | 0 => ids
  | i + 1 => (retained op r ids i).filter (tied op (r i))

/-- At least k distinct live maximum positions disappear in k restrictions.
    At each stage the output range is [0,1] plus any nonempty residual range. -/
theorem flag_cost {op : Graph} {r : Nat → Ranges} {ids : List Nat} {out k : Nat}
    (steps : ∀ i < k, Fits op (r i) (retained op r ids i))
    (ranges : ∀ i < k, ∃ t : Span, t.lo ≤ t.hi ∧ r i out = (Span.mk 0 1).plus t) :
    (retained op r ids k).length + k ≤ ids.length := by
  induction k with
  | zero => simp [retained]
  | succ i ih =>
    have before := ih (fun j h => steps j (by omega)) (fun j h => ranges j (by omega))
    obtain ⟨t, ht, heq⟩ := ranges i (by omega)
    have varies : (r i out).lo < (r i out).hi := by
      simp only [heq, Span.plus]
      omega
    have smaller := lose_one (steps i (by omega)) varies
    rw [retained]
    omega

#print axioms constant_if_all_tied
#print axioms lose_one
#print axioms flag_cost

end ApexTransfer
