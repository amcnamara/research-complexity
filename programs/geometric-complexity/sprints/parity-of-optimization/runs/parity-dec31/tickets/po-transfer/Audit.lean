import Std

/- Integer arithmetic of TRANSFER §1. All data are observations on a given
   trace. Neither the trace nor a maximizing witness is computed here. -/
namespace OneBitAudit

/-- Inputs remain available. Gate i may cite any earlier physical gate twice. -/
def Available {α : Type} (leaf : α → Prop) (row : Nat → α) (i : Nat) (x : α) : Prop :=
  leaf x ∨ ∃ j, j < i ∧ row j = x

def Trace {α : Type} (leaf : α → Prop) (step : α → α → α → Prop)
    (row : Nat → α) (s : Nat) : Prop :=
  ∀ i, i < s → ∃ x y, Available leaf row i x ∧ Available leaf row i y ∧ step x y (row i)

/-- Induction counts physical gates, independent of fan-out and path multiplicity. -/
theorem propagate {α : Type} {leaf : α → Prop} {step : α → α → α → Prop}
    {row : Nat → α} {s : Nat} (tr : Trace leaf step row s) (P : Nat → α → Prop)
    (start : ∀ x, leaf x → P 0 x)
    (keep : ∀ i x, P i x → P (i + 1) x)
    (advance : ∀ i x y z, step x y z → P i x → P i y → P (i + 1) z) :
    ∀ z, Available leaf row s z → P s z := by
  induction s with
  | zero =>
    rintro z (l | ⟨j, hj, _⟩)
    · exact start z l
    · omega
  | succ s ih =>
    have prev := ih (fun i hi => tr i (by omega))
    rintro z (l | ⟨j, hj, rfl⟩)
    · exact keep s z (prev z (.inl l))
    by_cases e : j = s
    · subst j
      obtain ⟨x, y, hx, hy, h⟩ := tr s (by omega)
      exact advance s x y (row s) h (prev x hx) (prev y hy)
    · exact keep s (row j) (prev (row j) (.inr ⟨j, by omega, rfl⟩))

structure Record where
  value : Int
  a : Int
  b : Int

def Input (z : Record) : Prop := z.a = z.value ∧ z.b = 0

/-- The three rows of the printed table, with the signed observation first. -/
inductive Paired (x y : Record) : Record → Prop
  | add : Paired x y ⟨x.value + y.value, x.a + y.a, x.b + y.b⟩
  | sub : Paired x y ⟨x.value - y.value, x.a + y.b, x.b + y.a⟩
  | join : Paired x y ⟨max x.value y.value, max (x.a + y.b) (y.a + x.b), x.b + y.b⟩

theorem parity {row : Nat → Record} {s : Nat} {z : Record}
    (tr : Trace Input Paired row s) (out : Available Input row s z) :
    z.value = z.a - z.b ∧ z.a + z.b = z.value + 2 * z.b ∧
    (z.a + z.b) % 2 = z.value % 2 := by
  have h := propagate tr (fun _ v => v.value = v.a - v.b)
    (by rintro x ⟨h1, h2⟩; omega) (fun _ _ h => h)
    (by intro i x y w hw hx hy; cases hw <;> dsimp <;> omega) z out
  omega

/-- b is a magnitude width. One sign bit is additional. -/
def Fits (b : Nat) (x : Int) : Prop := -(2^b : Int) < x ∧ x < (2^b : Int)

def PositiveStep (x y z : Int) : Prop := z = x + y ∨ z = max x y

theorem width {row : Nat → Int} {s b : Nat} {z : Int}
    (tr : Trace (Fits b) PositiveStep row s) (out : Available (Fits b) row s z) :
    Fits (b + s) z := by
  refine propagate tr (fun i x => Fits (b + i) x) (fun _ h => h) ?_ ?_ z out
  · intro i x hx
    unfold Fits at *
    rw [← Nat.add_assoc, Int.pow_succ]
    omega
  · intro i x y w hw hx hy
    unfold Fits at *
    rw [← Nat.add_assoc, Int.pow_succ]
    rcases hw with rfl | rfl <;> omega

#print axioms parity
#print axioms width

end OneBitAudit
